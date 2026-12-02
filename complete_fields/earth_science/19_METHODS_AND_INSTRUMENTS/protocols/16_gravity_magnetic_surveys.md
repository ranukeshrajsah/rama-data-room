---
title: "Protocol: Gravity and Magnetic Surveys"
authoring_agent: AG-FIN9
date: 2026-11-25
method: gravity_magnetic_surveys
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/16_gravity_magnetic_surveys.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Gravity and Magnetic Surveys


## 1. Purpose

Gravity and magnetic surveys measure spatial variations in Earth's gravitational and magnetic fields to map subsurface density and magnetization contrasts. Applications include mineral exploration (ore bodies, kimberlites), geological mapping (basement structure, faults, dykes), engineering (void detection, karst), archaeological prospection (kilns, ditches), and resource assessment (salt domes, hydrocarbon traps). Gravity effective to depths of ~1–50 km; magnetic typically ~0.1–10 km.

## 2. Physical/chemical principle

**Gravity**: Measures variations in gravitational acceleration (g) caused by subsurface density contrasts. A gravimeter measures absolute or relative gravity; corrections applied for latitude (normal gravity formula), elevation (free-air and Bouguer corrections), and terrain (terrain correction). Residual (Bouguer) anomalies reflect subsurface density variations; typically ±1–100 mGal. Forward modeling or inversion produces density models.

**Magnetic**: Measures variations in Earth's magnetic field caused by subsurface magnetization contrasts (magnetic susceptibility, remanence). Proton-precession or optically pumped magnetometers measure total field intensity; gradiometers measure vertical gradient. Corrections for diurnal variation, latitude, and elevation; reduction to pole (RTP) and analytic signal transforms aid interpretation. Anomalies typically ±1–1000 nT.

## 3. Instrumentation

**Gravity**: Absolute gravimeter (FG5, A10) or relative gravimeter (LaCoste & Romberg G, Scintrex CG-5/CG-6); GPS for elevation; barometer for tidal correction; field laptop.

**Magnetic**: Proton-precession magnetometer (GEM GSM-19/21, Scintrex MF-3); cesium or potassium optically pumped magnetometers (Geometrics G-823, Scintrex CS-3); gradiometer configurations; base station magnetometer for diurnal correction; GPS.

**Common**: GPS/GNSS positioning; field notebook; processing software ( Oasis Montaj, Geosoft, SimPEG, or equivalent).

## 4. Required materials

**Gravity**: Gravimeter (with thermal stability time); tripod; GPS; barometer; vehicle for access; field forms.

**Magnetic**: Magnetometer sensor; base station; cables; GPS; vehicle; non-magnetic tools (avoid ferrous materials near sensor).

## 5. Sampling procedure (field layout)

**Gravity**:
1. Establish benchmark stations; measure absolute gravity at base station or use published values.
2. Plan station spacing based on target depth and size (typically 100 m–5 km spacing; smaller for shallow targets).
3. At each station: set up gravimeter on stable ground; allow thermal equilibration (30–60 min for relative gravimeters); measure gravity (multiple readings if time permits).
4. Record elevation (GPS or spirit level + barometer), time, instrument drift, and environmental conditions.
5. Repeat measurements at benchmark stations every ~2–4 hours to monitor drift.
6. Cover survey area systematically; ensure adequate station density for target geometry.

**Magnetic**:
1. Plan line spacing based on target depth and strike (typically 50–500 m spacing; tighter for shallow/small targets).
2. Establish base station at magnetically quiet location; record continuous diurnal variation.
3. Walk or drive survey lines with magnetometer sensor held at constant height (~1–2 m above ground for ground surveys).
4. Record continuously along lines; mark line starts/ends and any obstacles or cultural features.
5. Repeat lines if time permits for quality check; ensure adequate line spacing for target geometry.
6. Avoid ferrous objects near sensor (vehicles, fences, power lines) that distort readings.

## 6. Calibration

**Gravity**:
- Verify gravimeter calibration with test mass or known gravity value.
- Monitor instrument drift via repeat benchmark measurements.
- Calibrate GPS elevation against known benchmarks; verify barometric pressure readings.
- Apply tidal corrections using published tidal models or software.

**Magnetic**:
- Calibrate magnetometer against known field value or reference site.
- Monitor base station for diurnal variation; apply corrections.
- Check sensor orientation and height consistency.
- Verify GPS positioning accuracy.

## 7. Measurement procedure

**Gravity**:
1. At each station: measure gravity with gravimeter; record readings until stable (typically 3–5 min for relative gravimeters).
2. Measure elevation with GPS or barometer; record instrument temperature.
3. Repeat measurements at benchmark stations every 2–4 hours; monitor drift.
4. Record field notes: ground conditions, access, weather, any disturbances.
5. Continue until survey area covered with adequate station density.

**Magnetic**:
1. At base station: record diurnal variation continuously throughout survey.
2. Along survey lines: walk or drive at constant speed; record magnetic field continuously at specified interval (e.g., 1–10 m).
3. Mark line numbers and any cultural features or obstacles.
4. Repeat critical lines or perform check lines for quality assurance.
5. Process data in real-time or post-field: remove diurnal variation, apply leveling, grid data.

## 8. Data recording

**Gravity**: Station coordinates (GPS), elevation, measured gravity, instrument drift, temperature, time, field notes.

**Magnetic**: Line coordinates (GPS or measured), magnetic field intensity (nT), diurnal correction values, sensor height, field notes.

## 9. Data processing

**Gravity**:
1. Apply drift correction (interpolate between benchmark measurements).
2. Apply tidal correction using published models or software.
3. Apply latitude correction (normal gravity formula) to remove latitude effect.
4. Apply free-air correction (elevation effect) and Bouguer correction (mass effect).
5. Apply terrain correction for nearby topographic features.
6. Grid Bouguer anomaly data; apply filters (regional-residual separation).
7. Interpret anomalies: forward modeling or inversion for density structure.
8. Validate with borehole or other geophysical data.

**Magnetic**:
1. Remove diurnal variation using base station data.
2. Apply leveling corrections (line-to-line leveling).
3. Grid magnetic field data.
4. Apply filters: reduction to pole (RTP), analytic signal, derivative filters, upward continuation.
5. Interpret anomalies: forward modeling or inversion for magnetization structure.
6. Validate with geological mapping or borehole data.

## 10. Interpretation

**Gravity**: Positive Bouguer anomalies = dense bodies (mafic/ultramafic rocks, ore bodies, salt domes); negative = low-density (sedimentary basins, granite batholiths, voids). Anomaly amplitude and wavelength indicate depth and size of source.

**Magnetic**: Positive anomalies = magnetized bodies (mafic rocks, iron formations, magnetic minerals); negative = demagnetized or reversed-polarity sources. RTP and analytic signal aid interpretation of source geometry and depth.

## 11. Uncertainty and error sources

**Gravity**: Elevation uncertainty (dominant error source; 1 m elevation error ≈ 0.3 mGal); instrument drift; tidal correction accuracy; terrain correction accuracy; latitude formula accuracy; environmental noise (wind, temperature).

**Magnetic**: Diurnal variation correction; cultural interference (power lines, vehicles, fences); sensor height consistency; latitude/elevation effects; remanent magnetization complexity.

## 12. Quality control

**Gravity**: Repeat benchmark measurements; verify elevation accuracy; check drift rates; compare with published gravity data where available.

**Magnetic**: Monitor base station data; check line leveling; verify sensor height; repeat critical lines; compare with regional magnetic maps.

## 13. Safety

Standard field safety for outdoor work; gravity surveys require careful site access (avoid steep terrain, unstable ground); magnetic surveys require awareness of overhead power lines (may require permits); no chemical hazards. For remote areas, ensure communication and emergency preparedness.

## 14. Limitations

Gravity: requires accurate elevation data (GPS or precise leveling); terrain correction critical in mountainous areas; depth of investigation depends on anomaly wavelength (longer wavelength = deeper source); cannot resolve small shallow features well.

Magnetic: remanent magnetization complicates interpretation; cultural interference can mask geological signals; depth of investigation limited (typically <10 km for most targets); cannot distinguish between magnetization sources without additional data.

## 15. Applications

Mineral exploration (ore bodies, kimberlites, iron formations); geological mapping (basement structure, faults, dykes); engineering (void detection, karst); archaeological prospection (kilns, ditches, hearths); resource assessment (salt domes, hydrocarbon traps); environmental (landfill mapping, groundwater).

## 16. Example investigations

- Mapping basement structure and fault systems for mineral exploration.
- Detecting kimberlite pipes or other intrusive bodies.
- Mapping salt domes or other density contrasts for hydrocarbon exploration.
- Detecting voids or karst features in engineering projects.
- Archaeological prospection of kilns, ditches, or hearths.
- Mapping permafrost or other subsurface features.

## 17. Standards and references

SEG geophysical standards; Telford et al., *Applied Geophysics*; Blakely, *Potential Theory in Gravity and Magnetic Applications*; Hinze et al., *Gravity and Magnetic Exploration*; Li & Oldenburg inversion methods. Verify current SEG/ASTM standards for specific applications.

## Open Questions

- What is the target depth, size, and expected density/magnetization contrast?
- What survey resolution (station/line spacing) is needed?
- What elevation/positioning accuracy is required (GPS vs precise leveling)?
- Are there cultural interference sources (power lines, vehicles, structures)?
- Are there access constraints or safety concerns?
- Are borehole or other data available for calibration and validation?

## Further Reading

- Blakely, R.J., *Potential Theory in Gravity and Magnetic Applications* (Cambridge).
- Hinze, W.J., et al., *Gravity and Magnetic Exploration: Principles, Applications, and Guidelines* (SEG).
- Telford et al., *Applied Geophysics* — gravity and magnetic chapters.
- Li & Oldenburg (1996) 3D gravity/magnetic inversion.
- SEG geophysical standards for survey design and data processing.
