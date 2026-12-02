---
title: "Protocol: Ground-Penetrating Radar (GPR)"
authoring_agent: AG-FIN9
date: 2026-11-25
method: ground_penetrating_radar
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/15_ground_penetrating_radar.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Ground-Penetrating Radar (GPR)

## 1. Purpose

Ground-penetrating radar uses electromagnetic (EM) pulses to image subsurface structures based on dielectric property contrasts. Applications include mapping bedrock, voids, utilities, archaeological features, permafrost, glacier ice, pavement layers, and moisture content. Effective depth ranges from <1 m (high-frequency, high-resolution) to ~30–50 m (low-frequency, lower resolution) depending on subsurface conditions and antenna frequency.

## 2. Physical/chemical principle

A GPR system transmits high-frequency EM pulses (typically 10 MHz–2.6 GHz) into the ground via an antenna. Reflections occur at interfaces where dielectric permittivity (ε) changes — typically moisture content, lithology, voids, or buried objects. The reflected signal is received by a second antenna; two-way travel time and amplitude are recorded. Depth is calculated from travel time using wave velocity v = c/√ε, where c is speed of light and ε is relative permittivity (typically 3–30 for geological materials). Common-midpoint (CMP) or common-offset surveys constrain velocity; hyperbolic fitting of diffraction hyperbolas estimates velocity and depth.

## 3. Instrumentation

- GPR control unit with data acquisition software
- Antenna pairs: bistatic (separate transmitter/receiver) or monostatic (combined); frequencies from 10 MHz (deep, low resolution) to 2.6 GHz (shallow, high resolution)
- Survey wheel or encoder for distance measurement; GPS for positioning
- Processing software: GPRSoft, Reflexw, RADAN, or equivalent
- Calibration targets (metal plate, known-depth reflector) for velocity/depth verification

## 4. Required materials

GPR system with appropriate antenna frequency for target depth; survey wheel/encoder; GPS; marking flags; field notebook; batteries; optional: velocity calibration targets, moisture meter for ground-truthing.

## 5. Sampling procedure (field layout)

1. Define survey lines based on objectives; choose antenna frequency based on target depth and required resolution (e.g., 400–900 MHz for ~1–5 m depth, 100–250 MHz for ~5–15 m, 10–100 MHz for >15 m).
2. Lay out survey lines with flags or GPS waypoints; typical line spacing depends on target geometry.
3. For 2D profiles, pull antenna pair along line at constant speed; maintain consistent antenna orientation and coupling to ground.
4. For 3D surveys, use parallel lines with spacing ≤ half target width; grid pattern.
5. For CMP or velocity calibration, perform separate measurements at a representative location.
6. Record antenna frequency, gain settings, survey speed, and any obstacles or changes in ground conditions.
7. Mark utility locations and avoid overhead power lines if using high-power antennas (rarely an issue for standard GPR).

## 6. Calibration

- Calibrate system with test target at known depth (metal plate, pipe) to verify travel time and velocity.
- Measure ground moisture content at representative locations; estimate permittivity from moisture or use CMP velocity analysis.
- Verify antenna coupling and system response on test surface.
- For depth-critical applications, perform velocity surveys (CMP, WARR, or hyperbola fitting) at multiple locations.

## 7. Measurement procedure

1. Assemble GPR system; select antenna frequency, gain, and filter settings appropriate for site conditions.
2. Perform system check on test target; verify signal quality and travel time.
3. Begin survey: pull antenna pair along transect at consistent speed (typically 1–5 km/h); maintain constant ground contact.
4. Monitor real-time display for signal quality; adjust gain if needed (avoid clipping).
5. Record position using encoder wheel or GPS; mark start/end and any notable features.
6. For 3D surveys, repeat for parallel lines at specified spacing.
7. For velocity calibration, perform CMP or collect diffraction hyperbolas from point targets.
8. Document field conditions: soil type, moisture, vegetation, obstacles, and any changes during survey.

## 8. Data recording

- Survey line coordinates (GPS or surveyed), antenna frequency, gain/filter settings, survey speed, raw radargrams, position data, field notes (soil type, moisture, obstacles, ground conditions), velocity calibration measurements.

## 9. Data processing

1. Import raw data; apply basic processing: time-zero correction, gain adjustments, background removal, bandpass filtering.
2. For 2D profiles, apply migration (Kirchhoff or Stolt) using estimated velocity to focus diffracting events.
3. For velocity analysis: use CMP gathers, hyperbola fitting, or common-midpoint velocity analysis; iterate migration with updated velocities.
4. For 3D surveys, assemble parallel 2D lines into volume; apply 3D migration if needed.
5. Interpret radargram features: planar reflectors (layer boundaries), hyperbolas (point targets/voids), chaotic zones (disturbed ground), amplitude variations (moisture/lithology changes).
6. Convert two-way travel time to depth using calibrated velocity; create depth sections or 3D volumes.
7. Validate interpretation with boreholes, trenches, or other geophysical data.

## 10. Interpretation

GPR reflections indicate dielectric contrasts: high-amplitude reflections = strong contrasts (voids, metal, water table, lithological boundaries); low-amplitude = gradual changes or homogeneous material. Common applications: bedrock topography (rough reflector), water table (strong reflector in many soils), voids/caves (hyperbolic or chaotic signatures), utilities (linear high-amplitude reflectors), archaeological features (subtle anomalies), permafrost (ice-rich zones high velocity, low attenuation).

## 11. Uncertainty and error sources

Velocity uncertainty (permits misestimation of depth by 10–30%); antenna coupling and ground contact; near-surface heterogeneity; clutter from roots, rocks, and cultural features; attenuation in conductive soils (clay, saline) limits depth; resolution decreases with depth; migration artifacts; interpretation ambiguity (multiple explanations for similar signatures).

## 12. Quality control

- Perform velocity calibration at representative locations; verify with known targets.
- Check data quality in real-time; re-survey poor-quality lines.
- Compare GPR interpretations with boreholes or trenches where possible.
- Test sensitivity of migration to velocity variations.
- Document ground conditions that may affect results (moisture, soil type).

## 13. Safety

GPR uses low-power RF; no significant radiation hazard at standard powers. Standard field safety for outdoor work; avoid antenna contact with overhead power lines (rare but possible with high-power systems). No chemical hazards. In some jurisdictions, GPR may require permits for certain applications (archaeology, utilities).

## 14. Limitations

Depth limited by subsurface conductivity (clay, saline water attenuate signal); resolution decreases with depth (typically ~λ/4, where λ = v/f); cannot penetrate highly conductive materials; interpretation requires velocity calibration; clutter from near-surface heterogeneity can obscure deeper targets; 3D surveys require significant data volume and processing; not suitable for all soil types (e.g., very dry sand may have insufficient dielectric contrast).

## 15. Applications

Engineering (bedrock depth, void detection, utility mapping); archaeology (feature detection, site mapping); geology (permafrost, glacier ice, sediment stratigraphy); environmental (contaminant plume boundaries, moisture mapping); infrastructure (pavement evaluation, concrete inspection); forensics.

## 16. Example investigations

- Mapping bedrock topography for foundation design.
- Detecting voids or karst features in engineering projects.
- Mapping archaeological features (walls, pits, burials) non-destructively.
- Characterizing permafrost extent and active layer thickness.
- Mapping utility corridors and subsurface infrastructure.
- Glacier ice thickness and internal structure studies.

## 17. Standards and references

ASTM D6432 (standard guide for GPR); SEG geophysical standards; Jol, *Ground Penetrating Radar Theory and Applications*; Conyers, *Ground-Penetrating Radar for Archaeology*; Neal, *Ground-Penetrating Radar and Its Use in Sedimentary Geology*. Verify current ASTM/SEG standards for specific applications.

## Open Questions

- What is the target depth and required resolution for the survey?
- Which antenna frequency balances penetration and resolution for the site conditions?
- What is the expected subsurface conductivity (soil type, moisture, salinity)?
- Are there access constraints or safety concerns (utilities, structures)?
- Are borehole or other data available for velocity calibration and validation?

## Further Reading

- Jol, H.M., *Ground Penetrating Radar Theory and Applications* (Elsevier).
- Conyers, L.B., *Ground-Penetrating Radar for Archaeology* (Rowman & Littlefield).
- Neal, A., *Ground-Penetrating Radar and Its Use in Sedimentary Geology*.
- ASTM D6432 standard guide.
- Grasmueck et al. (2005) 3D GPR applications review.
