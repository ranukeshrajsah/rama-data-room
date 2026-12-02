---
title: "Protocol: GNSS Crustal Deformation Monitoring"
authoring_agent: AG-FIN9
date: 2026-11-25
method: gnss_crustal_monitoring
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/17_gnss_crustal_monitoring.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: GNSS Crustal Deformation Monitoring


## 1. Purpose

Global Navigation Satellite System (GNSS) crustal monitoring measures precise positions of ground stations over time to detect crustal deformation — tectonic strain accumulation, fault slip, volcanic deformation, landslide movement, and glacial isostatic adjustment. Applications include earthquake hazard assessment, volcano monitoring, landslide early warning, and geodetic reference frame maintenance. Precision ranges from ~mm-level (daily solutions) to ~sub-mm (long-term averaging).

## 2. Physical/chemical principle

GNSS receivers track signals from multiple satellites (GPS, GLONASS, Galileo, BeiDou) to determine precise three-dimensional positions (latitude, longitude, height) via carrier-phase measurements. Precise Point Positioning (PPP) or network-based methods (RTK, double-differencing) yield daily or sub-daily positions with mm-level precision. Time series of positions reveal displacement rates and episodic events (earthquakes, volcanic inflation/deflation, landslides). Tropospheric and ionospheric delays, satellite orbits/clocks, and multipath are modeled or reduced through network processing.

## 3. Instrumentation

- GNSS receiver: geodetic-grade (e.g., Trimble NetR9, Septentrio PolaRx5, Javad Triumph) with multi-constellation, multi-frequency capability
- Antenna: choke ring or ground plane antenna for multipath reduction; radome for weather protection
- Monument: concrete pillar, drilled braced monument, or bedrock-mounted for stability
- Data logger with sufficient storage; solar power and battery for remote sites
- Communication: cellular, radio, or satellite telemetry for real-time or near-real-time data
- Processing software: GIPSY-OASIS, Bernese, GAMIT/GLOBK, RTKLIB, or commercial packages (Trimble Business Center, Topcon)

## 4. Required materials

Geodetic GNSS receiver and antenna; monument materials (concrete, rebar, epoxy); drilling equipment for bedrock monuments; solar panels and batteries; telemetry equipment (cellular modem, radio, satellite terminal); field laptop; survey equipment (total station, levels) for monument stability checks; spare parts.

## 5. Sampling procedure (station installation)

1. Select site based on geological stability, sky visibility, and proximity to features of interest (faults, volcanoes, landslides).
2. Install monument: concrete pillar (1–2 m deep) or drilled braced monument into stable bedrock; ensure monument is thermally stable and not subject to frost heave or soil movement.
3. Mount antenna on monument with stable mount; orient north; verify antenna height measurement.
4. Install receiver, power system, and telemetry equipment; verify all connections.
5. Test data acquisition: record 24-hour session; verify satellite tracking, data quality, and telemetry.
6. Document monument: coordinates (surveyed), antenna height, installation date, site conditions, nearby features.
7. Establish monument stability by repeated surveys over weeks to months.

## 6. Calibration

- Verify receiver and antenna calibration parameters (absolute/relative antenna phase center offsets); use IGS calibration values.
- Calibrate monument height measurement; verify antenna orientation.
- Establish monument stability through repeat surveys or monument tilt sensors.
- Verify telemetry and data logging systems; test power system under load.

## 7. Measurement procedure

1. Continuous operation: receiver logs 24/7 at specified interval (typically 30 s or 1 s sampling for geodetic applications).
2. For campaign surveys: occupy monument for 4–24 hours with geodetic receiver; ensure good satellite geometry and minimal multipath.
3. Record meteorological data if available (pressure, temperature) for tropospheric modeling.
4. For real-time applications, configure RTK or network-RTK with local reference stations.
5. Monitor data quality: satellite count, PDOP, data gaps, signal quality.
6. For monument stability, perform periodic total station or level surveys.
7. Download or transmit data regularly; verify data completeness.

## 8. Data recording

- Station coordinates (monument and antenna phase center), antenna height, receiver/antenna serial numbers, calibration parameters, observation files (RINEX), meteorological data, monument stability measurements, field notes (site conditions, vegetation, nearby construction).

## 9. Data processing

1. Quality-check raw data: satellite count, data gaps, multipath indicators, cycle slips.
2. Process daily solutions: PPP or network processing using precise orbits/clocks; apply tropospheric and ionospheric models; estimate coordinates, tropospheric delays, and ambiguities.
3. For campaign data, process with GAMIT/GLOBK or similar: estimate daily coordinates relative to reference frame.
4. Time series analysis: remove outliers, apply noise model (white + flicker noise), estimate velocity and acceleration; identify episodic events.
5. For real-time, apply RTK or network solutions; monitor displacement thresholds for alerting.
6. Reference frame alignment: align solutions to ITRF or regional reference frame.

## 10. Interpretation

Position time series reveal: secular velocity (tectonic plate motion, strain accumulation); episodic displacements (earthquakes, volcanic events, landslides); seasonal signals (hydrological loading, thermal expansion); monument instability (monument vs tectonic signal discrimination via monument stability checks and neighboring stations). Interpretation requires knowledge of regional tectonics and reference frame.

## 11. Uncertainty and error sources

Reference frame realization (~1–3 mm); tropospheric modeling errors; multipath (site-dependent); monument instability; antenna phase center variations; satellite geometry; data gaps; seasonal signals; monument thermal expansion. Daily position precision typically ~2–5 mm horizontal, ~5–10 mm vertical; velocity precision improves with time (~0.1–1 mm/yr after years of data).

## 12. Quality control

- Verify monument stability through repeat surveys; check for monument tilt or movement.
- Monitor data quality: satellite count, PDOP, cycle slips, multipath.
- Compare daily solutions for outliers; apply noise model.
- Cross-check with neighboring stations to discriminate monument vs tectonic signals.
- Verify reference frame alignment; check for systematic offsets.

## 13. Safety

Standard field safety for monument installation (drilling, concrete work, traffic); remote site access may require wilderness safety training; electrical safety for power systems; lightning protection for antennas; no chemical hazards. For volcano or landslide sites, follow hazard-specific safety protocols.

## 14. Limitations

Requires stable monument (bedrock preferred); multipath and tropospheric errors limit precision; seasonal signals can obscure tectonic signal; monument instability can mimic tectonic motion; real-time applications require robust telemetry and processing; reference frame realization uncertainty; cannot detect deformation faster than sampling interval or smaller than noise level.

## 15. Applications

Earthquake hazard (strain accumulation, fault locking); volcano monitoring (inflation/deflation, eruption precursors); landslide monitoring (slow-moving to rapid); glacial isostatic adjustment; dam and infrastructure monitoring; reference frame maintenance; scientific research (tectonics, geodesy).

## 16. Example investigations

- Monitoring strain accumulation on active faults for earthquake forecasting.
- Detecting volcanic inflation/deflation preceding eruptions.
- Tracking landslide movement rates and acceleration.
- Measuring post-glacial rebound or other isostatic processes.
- Monitoring dam deformation or infrastructure stability.
- Establishing or maintaining regional geodetic reference frames.

## 17. Standards and references

IGS (International GNSS Service) standards and products; ITRF (International Terrestrial Reference Frame) documentation; UNAVCO GNSS processing guidelines; Blewitt et al. GNSS time series analysis methods; Bock & Melgar GNSS geodesy reviews. Verify current IGS/ITRF products and processing standards.

Practical considerations for station networks: colocate monuments with borehole strainmeters, tiltmeters, or continuous GNSS receivers where possible to cross-validate displacement signals; for fault-zone networks, use station spacing of ~10–50 km for interseismic strain mapping and denser spacing across locked fault patches; process daily solutions with consistent software and product versions to avoid introducing processing-related offsets in the time series. For volcano monitoring, real-time streaming (1 Hz or higher) with automated displacement alerts is often required; for long-term tectonic studies, 30 s sampling with daily solutions is sufficient and reduces data volume.

## Open Questions

- What is the required precision (mm vs sub-mm) and temporal resolution (daily vs real-time)?
- What monument type is appropriate for the site (concrete pillar vs drilled braced vs bedrock)?
- What processing strategy (PPP vs network RTK vs double-differencing)?
- What reference frame and products will be used (IGS final orbits vs real-time)?
- What telemetry and power requirements are needed for remote sites?
- Are there monument stability concerns (frost heave, soil movement, nearby construction)?

## Further Reading

- Blewitt et al. (2018) GNSS time series analysis review.
- Bock & Melgar (2016) GNSS geodesy review.
- IGS website documentation and products.
- UNAVCO GNSS data processing guidelines.
- Tregoning & Watson (2009) GNSS deformation monitoring review.
