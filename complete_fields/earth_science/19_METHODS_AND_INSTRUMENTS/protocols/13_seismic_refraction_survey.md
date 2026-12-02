---
title: "Protocol: Seismic Refraction Survey"
authoring_agent: AG-FIN9
date: 2026-11-25
method: seismic_refraction_survey
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/13_seismic_refraction_survey.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Seismic Refraction Survey

## 1. Purpose

Seismic refraction surveys determine subsurface velocity structure by measuring the travel time of refracted seismic waves (typically P-waves) through layered media. Applications include mapping bedrock depth, weathering profiles, fault zones, permafrost, aggregate resource assessment, and engineering site characterization. Typically effective to depths of ~30–100 m depending on energy source and receiver spacing.

## 2. Physical/chemical principle

A seismic source generates compressional waves that travel through subsurface layers. When a wave encounters a velocity increase at a layer boundary, energy is refracted along the interface (head waves). Geophones at increasing offsets record first-arrival times; plotting travel time vs. offset yields a t-x curve. For a two-layer model, the crossover distance and slope of the refracted branch yield layer velocities (v₁, v₂) and thickness (h₁) via:

h₁ = v₁·v₂·tᵢ / (2·√(v₂²−v₁²))

where tᵢ is the intercept time. Multi-layer models require more sophisticated inversion (e.g., GRM, delay-time, or tomographic methods).

## 3. Instrumentation

- Seismic source: hammer and plate (shallow), accelerated weight drop, small explosive charges, or vehicle-mounted sources ( Vibroseis) for deeper targets
- Geophones: single-component vertical geophones (4.5 Hz or 10 Hz natural frequency typical); multi-channel seismograph (24–48+ channels)
- Cables or wireless telemetry; GPS for station coordinates
- Field laptop with acquisition software
- Processing software: SeisImager, PickWin/RefractionTomography, or equivalent

## 4. Required materials

Geophone spread (typically 24–48 channels at 1–5 m spacing); seismic source and trigger; measuring tape or GPS; field notebook; batteries; cables; safety flags/cones for road surveys; permits for explosive sources if used.

## 5. Sampling procedure (field layout)

1. Define survey line(s) based on geological/engineering objectives; lay out geophone spread with consistent spacing.
2. For 2D profiles, use roll-along spread or fixed spread with source at multiple offsets.
3. For 3D coverage, use parallel 2D lines or grid pattern.
4. Record GPS coordinates for each geophone and source point.
5. Ensure geophones are firmly coupled to ground (spike into soil; use weighted base plates on pavement).
6. For each shot: place source at defined offset (e.g., 0, ±10, ±20 m from spread ends and intermediate positions), trigger, record first arrivals on all channels.
7. Repeat with sufficient shot spacing (typically equal to or half geophone spacing) for adequate ray coverage.
8. Record field notes: lithology, water table, cultural noise, weather conditions.

## 6. Calibration

- Calibrate geophones and seismograph with known test signal; verify channel polarity and timing.
- Measure geophone spacing accurately; verify cable lengths and channel assignments.
- Record source characteristics (hammer mass, drop weight, explosive type/charge) for reproducibility.
- For explosive sources, calibrate depth charges and shot hole conditions; record charge weight and stemming.

## 7. Measurement procedure

1. Set up geophone array; verify all channels responding and noise levels acceptable.
2. Position source at first shot point; connect trigger (e.g., plate accelerometer or hammer switch).
3. Fire source; record shot gather on all channels.
4. Visually inspect shot gather for first arrivals, noise, and signal quality.
5. Repeat for all source positions along the line.
6. For each shot, pick first-arrival times on each trace (P-wave onset); record picks in field or processing software.
7. Move spread forward (roll-along) or maintain fixed spread for walkaway survey depending on objectives.
8. Continue until desired profile length and depth coverage achieved.

## 8. Data recording

- Shot coordinates (source and receivers), geophone spacing, source type/energy, first-arrival pick times for each trace, field notes (noise, coupling issues, water table), GPS coordinates.

## 9. Data processing

1. Quality-check shot gathers; reject noisy or clipped traces.
2. Pick first arrivals consistently; ensure picks are on P-wave onset, not noise or S-wave.
3. Plot t-x curves; identify crossover points and refracted branches.
4. Apply refraction analysis: for two-layer model, compute v₁, v₂, and thickness using standard formulas.
5. For multi-layer: use GRM (Generalized Reciprocal Method), delay-time method, or tomographic inversion (e.g., using first-arrival travel-time inversion).
6. Construct velocity-depth model; convert velocities to geological interpretation (e.g., weathered rock ~500–1500 m/s, fresh rock ~3000–6000 m/s, water table may affect shallow velocities).
7. Validate model with forward modeling and uncertainty estimates.

## 10. Interpretation

Velocity increases typically indicate: compaction with depth, water table (P-wave velocity increases in saturated zone), lithological boundaries (soil→weathered rock→fresh rock), or structural features (faults may show velocity anomalies). Layer thickness and velocity provide engineering parameters (bedrock depth, rippability) and geological constraints. Low-velocity zones (e.g., fractured rock, voids) may not be resolved by refraction — use reflection or other methods.

## 11. Uncertainty and error sources

First-arrival picking uncertainty (~1–5 ms); geophone spacing errors; source position errors; lateral velocity variations violating layered assumption; noise and cultural interference; near-surface heterogeneity; depth of investigation limited by source energy and offset range (typically ~1/3–1/5 of maximum offset); blind zones for low-velocity layers.

## 12. Quality control

- Verify geophone coupling and spacing accuracy.
- Check shot gathers for consistent first arrivals; reject poor shots.
- Ensure sufficient offset coverage (reverse shots recommended).
- Compare velocity model with borehole data or other geophysical methods where available.
- Test model stability with different inversion parameters.

## 13. Safety

Seismic sources pose noise hazards (hearing protection required); explosive sources require licensed blaster, permit, exclusion zone, and compliance with local regulations. Road surveys require traffic control and permits. Electrical equipment requires standard electrical safety. No chemical hazards unless explosives used.

## 14. Limitations

Requires velocity increasing with depth (low-velocity layers are "hidden"); depth of investigation limited by source energy and spread length; resolution decreases with depth; lateral velocity variations can produce misleading models; cannot directly image steeply dipping structures as well as reflection methods; environmental noise (traffic, wind, rain) can degrade data quality.

## 15. Applications

Engineering site characterization (bedrock depth, rippability); aggregate and groundwater resource assessment; fault and fracture zone mapping; permafrost and glacial deposit studies; archaeological prospection (bedrock topography); pipeline and foundation studies.

## 16. Example investigations

- Mapping bedrock depth for foundation design or aggregate exploration.
- Characterizing weathering profiles over crystalline bedrock.
- Locating fault zones and fracture networks in engineering projects.
- Mapping permafrost thickness and active layer.
- Assessing aggregate resource thickness and quality.

## 17. Standards and references

ASTM D5777 (refraction seismic for engineering); SEG geophysical standards; Telford et al., *Applied Geophysics* (refraction methods chapter); Lillie, *Geophysical Investigation of Onshore Faults*; USGS techniques for shallow seismic surveys. Verify current ASTM/SEG standards for specific applications.

Common pitfalls: picking the refraction rather than the direct arrival on noisy traces; assuming a simple layered model where the geology is complex (gradational velocities, dipping layers, lateral variations); insufficient maximum offset producing no crossover and therefore no refractor information; roll-along geometry gaps that leave areas with poor ray coverage. Where layer dips exceed ~10–15°, apply dip corrections or use tomographic inversion rather than the simple flat-layer formulas. Always acquire reverse-direction shots — they reveal asymmetry caused by dipping interfaces or lateral velocity gradients and are essential for interpreting real geology rather than an artifact.

## Open Questions

- What is the target depth and required resolution for the survey?
- What source energy is appropriate (hammer for <10 m, weight drop or explosive for deeper)?
- Are there access constraints (urban areas, water bodies, vegetation)?
- Are borehole or other geophysical data available for calibration?

## Further Reading

- Telford et al., *Applied Geophysics* — refraction theory and practice.
- Kearey et al., *An Introduction to Geophysical Exploration* — refraction chapter.
- Redpath (1973) generalized reciprocal method.
- Zelt & Smith tomographic refraction inversion.
- ASTM D5777 and related engineering geophysics standards.
