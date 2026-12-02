---
title: "Protocol: Electrical Resistivity Survey (ERT)"
authoring_agent: AG-FIN9
date: 2026-11-25
method: electrical_resistivity_survey
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/14_electrical_resistivity_survey.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Electrical Resistivity Survey (ERT)

## 1. Purpose

Electrical resistivity surveys measure the subsurface distribution of electrical resistivity by injecting current into the ground and measuring resulting potential differences. Applications include mapping groundwater, contaminant plumes, bedrock topography, voids, permafrost, clay layers, archaeological features, and geological structures. Effective depths range from <1 m (high-resolution shallow) to >100 m (deep exploration) depending on array geometry and electrode spacing.

## 2. Physical/chemical principle

Current injected through two electrodes (current electrodes, C1/C2) creates a potential field; voltage measured between two potential electrodes (P1/P2) yields apparent resistivity. For a homogeneous half-space, apparent resistivity ρₐ is computed from the measured voltage ΔV, injected current I, and electrode geometry. For multi-electrode (ERT) systems, multiple electrode configurations are used (Wenner, Schlumberger, dipole-dipole, pole-dipole, gradient) to sample different depth ranges. Inversion of apparent resistivity data produces a 2D/3D resistivity model.

## 3. Instrumentation

- Multi-electrode resistivity system: 48–256 electrodes, cable with electrode take-outs, switch box, transmitter/receiver, GPS
- Electrode types: stainless steel stakes (shallow), driven rods, or permanently installed electrodes for monitoring
- Field laptop with acquisition software
- Processing/inversion software: RES2DINV, ZondRes2D, pyGIMLi, or equivalent
- Auxiliary: measuring tape, flags, batteries, charger

## 4. Required materials

Electrode cables and take-outs; stainless steel electrodes (~0.5–1 m); water for electrode contact (or saline solution in arid areas); field notebook; GPS; vehicle for electrode deployment if needed; soil conductivity meter for quality control.

## 5. Sampling procedure (field layout)

1. Define survey line(s) based on objectives; choose electrode spacing based on target depth (spacing ≈ depth/3 to depth/5 for reliable resolution).
2. Lay out electrode cable with consistent spacing (typically 1–10 m depending on target depth and resolution).
3. For 2D profiles, use roll-along or fixed spread; for 3D, use grid pattern with multiple parallel lines.
4. Drive electrodes into ground ensuring good contact; pour water at electrode points if contact resistance high (>~10 kΩ acceptable, >100 kΩ problematic).
5. Record electrode positions with GPS or measuring tape.
6. For each measurement configuration (e.g., Wenner or dipole-dipole), the system automatically cycles through electrode combinations.
7. For time-lapse monitoring, install permanent electrodes and repeat measurements on schedule.

## 6. Calibration

- Verify system calibration with test resistor or known-resistivity test site.
- Check electrode contact resistance before measurements; re-drive or add water if needed.
- Record instrument settings (current range, stacking, measurement time) for reproducibility.
- For monitoring studies, establish baseline measurements and check drift.

## 7. Measurement procedure

1. Connect electrodes to cable; verify all electrodes responding (contact resistance check).
2. Select measurement protocol (array type, spacing, number of levels) based on target depth and resolution.
3. Initiate data acquisition; system cycles through electrode combinations automatically.
4. Monitor data quality in real-time; check for noisy or outlier measurements.
5. For each measurement, record: electrode configuration, current injected, measured voltage, apparent resistivity, contact resistance, data quality flags.
6. Repeat measurements for stacked traces if noise high; average stacked readings.
7. Complete all planned measurement configurations; roll spread forward if needed for longer profiles.
8. For monitoring, repeat on schedule with identical electrode positions and settings.

## 8. Data recording

- Electrode positions (GPS or measured), spacing, array type, measurement protocol, raw apparent resistivity data (electrode positions, current, voltage, calculated apparent resistivity), contact resistance values, data quality flags, field notes (soil type, moisture, vegetation, access constraints).

## 9. Data processing

1. Quality-check raw data: remove outliers, check for negative resistivities (indicate poor contact or noise), verify geometric factor calculations.
2. Filter noisy data; consider removing or down-weighting poor-quality measurements.
3. Invert apparent resistivity data using appropriate software (smooth or robust inversion); choose mesh parameters, regularization, and constraints.
4. Validate inversion: check RMS misfit, examine residuals, test model sensitivity, compare with borehole or other data.
5. Convert resistivity model to geological interpretation: low resistivity = clay, saline water, contaminated zones; high resistivity = fresh rock, air-filled voids, resistive lithologies.
6. For time-lapse, compute resistivity changes between surveys; identify zones of change.

## 10. Interpretation

Resistivity correlates with porosity, pore-fluid conductivity (salinity, temperature), clay content, and lithology. Typical ranges: fresh water-saturated sediments ~10–1000 Ω·m; clay-rich ~1–10 Ω·m; saline water ~0.1–10 Ω·m; fresh bedrock ~1000–100,000 Ω·m; air-filled voids ~10⁶–10⁹ Ω·m. Interpretation requires calibration with borehole or laboratory data; resistivity alone is non-unique — combine with geological context.

## 11. Uncertainty and error sources

Electrode contact resistance and coupling; noise (power lines, telluric currents, cultural interference); lateral resistivity variations; inversion non-uniqueness; depth of investigation depends on array geometry and spacing (typically ~5–10× maximum electrode spacing for reliable resolution); near-surface heterogeneity; seasonal moisture changes affecting resistivity.

## 12. Quality control

- Check contact resistance before and after measurements; re-drive electrodes if resistance changes significantly.
- Examine raw data for outliers and negative values; remove or flag poor-quality data.
- Compare inversion results with borehole logs or other geophysical methods.
- For monitoring, verify electrode stability and repeatability.
- Test sensitivity of inversion to regularization parameters.

## 13. Safety

Electrical hazard: current injected is low (<500 mA typical) but electrodes and cables must be insulated; avoid contact with electrodes during measurement; use caution near buried utilities. Standard field safety for outdoor work; no chemical hazards. For deep surveys, higher currents may require additional precautions.

## 14. Limitations

Non-unique inversion (multiple models can fit data); depth of investigation limited by array length (typically 10–20% of total spread length for reliable resolution); near-surface heterogeneity can distort deeper structure; resistivity depends on multiple factors (porosity, fluid, clay, temperature, frequency) making interpretation ambiguous without calibration; cultural noise can degrade data; seasonal moisture changes affect results.

## 15. Applications

Groundwater exploration and mapping; contaminant plume delineation; bedrock depth mapping; permafrost and active layer studies; archaeological prospection; civil engineering (void detection, leakage); mining (ore body mapping); environmental monitoring (time-lapse contaminant tracking).

## 16. Example investigations

- Mapping groundwater table and aquifer geometry.
- Delineating contaminant plumes from industrial sites or landfills.
- Mapping bedrock topography for foundation design.
- Monitoring permafrost degradation or thaw settlement.
- Detecting voids or karst features in engineering projects.
- Time-lapse monitoring of saline intrusion or contaminant migration.

## 17. Standards and references

ASTM D6431 (standard test method for electrical resistivity); SEG geophysical standards; Daily et al. ERT methodology papers; Binley & Slater (eds.) *Near-Surface Applied Geophysics*; Kearey et al. *An Introduction to Geophysical Exploration*. Verify current ASTM standards for specific applications.

Array selection guidance: Wenner and Schlumberger arrays give good depth penetration but coarse near-surface resolution; dipole-dipole and pole-dipole give finer shallow resolution but less depth; gradient arrays are efficient for monitoring. For most 2D profiling, a combination of array types or a multi-channel roll-along with dipole-dipole plus Wenner measurements provides complementary depth and resolution. Inversion results are non-unique — report the misfit level and examine sensitivity of the final model to regularization choices before interpreting specific features as geological boundaries.

## Open Questions

- What is the target depth and required resolution for the survey?
- Which array geometry (Wenner, dipole-dipole, Schlumberger) is appropriate for the objectives?
- What electrode spacing balances depth of investigation and resolution?
- Are borehole or other data available for calibration and validation?
- Are there access constraints (utilities, structures, vegetation)?

## Further Reading

- Binley & Slater (eds.), *Near-Surface Applied Geophysics* (SEG).
- Daily & Ramirez (2000) ERT methodology.
- Loke et al. RES2DINV documentation and tutorials.
- ASTM D6431 standard test method.
- Kearey et al., *An Introduction to Geophysical Exploration* — resistivity chapter.
