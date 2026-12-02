---
title: "Protocol: InSAR (Interferometric Synthetic Aperture Radar) Processing"
authoring_agent: AG-FIN9
date: 2026-11-25
method: insar_processing
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/18_insar_processing.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: InSAR (Interferometric Synthetic Aperture Radar) Processing

## 1. Purpose

Interferometric Synthetic Aperture Radar (InSAR) uses pairs of SAR satellite images to measure surface deformation with millimeter-to-centimeter precision. Applications include earthquake deformation mapping, volcano monitoring, landslide detection, subsidence (groundwater, mining), glacier flow, and infrastructure monitoring. Effective for large areas (100s km²) and inaccessible regions; spatial resolution ~10–100 m depending on satellite.

## 2. Physical/chemical principle

SAR satellites emit microwave pulses and record backscattered echoes, creating amplitude and phase images. Interferometry combines two SAR acquisitions of the same area: the phase difference between acquisitions encodes range change (deformation) plus atmospheric, orbital, and topographic effects. After co-registration, interferogram formation, and phase unwrapping, the unwrapped phase is converted to line-of-sight displacement: Δd = (λ/4π)·Δφ, where λ is radar wavelength. Multi-temporal methods (SBAS, PSI) stack interferograms to improve precision and separate deformation from atmospheric noise.

## 3. Instrumentation

- SAR satellite data: Sentinel-1 (C-band, 5.4 GHz, 20 m resolution, 6–12 day repeat), ALOS-2 (L-band, 23.6 cm wavelength, better coherence in vegetated areas), TerraSAR-X/TanDEM-X (X-band, 3 cm wavelength, high resolution), COSMO-SkyMed
- Processing software: ISCE, MintPy, SNAP, GAMMA, SARscape, or commercial packages
- High-performance computing for large datasets; GPU acceleration for some algorithms
- Reference data: DEM for topographic correction (SRTM, TanDEM-X, ALOS World 3D)
- GNSS or leveling data for validation

## 4. Required materials

SAR image pairs or stacks (Single Look Complex or detected products); DEM; orbit files (precise or restituted); processing software and computing resources; reference GPS/leveling data for validation; atmospheric data (GNSS zenith delays, weather models) for advanced corrections.

## 5. Sampling procedure (data acquisition planning)

1. Define study area and target deformation signal (earthquake, volcano, landslide, subsidence).
2. Select satellite and acquisition parameters based on target: C-band for most applications, L-band for vegetated/coherent areas, X-band for high-resolution urban monitoring.
3. Download SAR scenes covering study area and time period of interest; ensure adequate temporal baseline (<~100 days for C-band coherence) and perpendicular baseline (<~300 m typical).
4. For time-series analysis, acquire multiple scenes spanning the period of interest (minimum ~10–20 scenes for SBAS/PSI).
5. Obtain precise orbits; verify orbit quality and availability.
6. Collect reference data: DEM, GPS/leveling for validation, meteorological data for atmospheric correction if needed.

## 6. Calibration

- Verify orbit files (precise preferred over restituted); apply orbit correction if needed.
- Check DEM quality; verify vertical datum and resolution; consider DEM error effects on topographic phase.
- Calibrate phase-to-displacement conversion using known displacement events or reference targets.
- Verify SAR geometry: incidence angle, azimuth, Doppler centroid; check for systematic errors.

## 7. Measurement procedure

1. Import SAR SLC data; apply orbit correction and focusing if needed.
2. Co-register secondary image to primary (or vice versa) using amplitude cross-correlation; achieve sub-pixel accuracy.
3. Form interferogram: multiply co-registered images, extract phase; apply flat-earth phase removal.
4. Remove topographic phase using DEM and baseline; estimate residual baseline error.
5. Filter interferogram (Goldstein or adaptive filter) to reduce noise; unwrap phase.
6. Convert unwrapped phase to line-of-sight displacement; apply atmospheric correction if needed.
7. For time-series: generate multiple interferograms (all pairs or SBAS network); apply SBAS or PSI processing to estimate time series of deformation.
8. Geocode results to map coordinates; apply tropospheric correction (GNSS, weather models, or empirical methods).

## 8. Data recording

- SAR scene metadata (dates, orbits, geometry), interferogram pairs used, baseline parameters, unwrapped phase, displacement maps (LOS), coherence maps, atmospheric correction data, reference data used, processing parameters.

## 9. Data processing

1. Quality-check interferograms: coherence, baseline, atmospheric noise.
2. Select coherent pixels (coherence >~0.3–0.5 typical); mask low-coherence areas.
3. For single interferogram: interpret displacement field; separate deformation from atmospheric artifacts using spatial patterns or independent data.
4. For time-series (SBAS/PSI): estimate displacement time series at each pixel; separate linear trend, seasonal signals, and episodic events; compute velocity maps.
5. Apply atmospheric correction: GNSS zenith delays, weather model delays, or empirical methods (e.g., correlation with elevation).
6. Decompose line-of-sight displacement into vertical and horizontal components if multiple geometries available (ascending + descending).
7. Validate with GPS/leveling data; assess uncertainty and error sources.

## 10. Interpretation

Deformation patterns indicate: tectonic strain (earthquake cycles, interseismic coupling); volcanic inflation/deflation (magma movement); landslide motion (spatially coherent displacement); subsidence (groundwater extraction, mining, compaction); glacier flow; infrastructure settlement. Interpretation requires knowledge of satellite geometry (LOS direction), atmospheric effects, and geological context.

## 11. Uncertainty and error sources

Atmospheric delays (dominant error source; can be several cm in tropics); orbital errors; DEM errors (topographic phase residuals); decorrelation (vegetation, moisture, temporal baseline); phase unwrapping errors; baseline errors; processing artifacts. Typical precision: ~1–5 mm for SBAS/PSI with good coherence; single interferograms ~1–3 cm.

## 12. Quality control

- Check coherence maps; mask low-coherence pixels.
- Verify baseline parameters; exclude pairs with excessive baseline.
- Compare time-series results with GPS/leveling data; check for systematic biases.
- Test sensitivity to atmospheric correction methods.
- Examine residual phase for unwrapping errors or artifacts.
- Cross-validate with independent deformation measurements.

## 13. Safety

No field safety hazards for satellite data processing (all work in office/compute environment). Data access may require registration and agreement to terms; some data sources require purchase. No radiation or chemical hazards.

## 14. Limitations

Line-of-sight measurement only (need multiple geometries for 3D); atmospheric noise limits precision; decorrelation in vegetated/coherent areas; temporal aliasing for fast deformation; cannot measure deformation between acquisitions (misses events shorter than revisit time); DEM errors propagate to topographic phase; large baseline pairs have poor coherence; processing complexity requires expertise.

## 15. Applications

Earthquake deformation mapping (coseismic, interseismic, postseismic); volcano monitoring (inflation/deflation, eruption precursors); landslide detection and monitoring; subsidence (groundwater, mining, urban); glacier velocity; infrastructure monitoring; crustal deformation studies.

## 16. Example investigations

- Mapping coseismic deformation from earthquakes (fault slip distribution, stress transfer).
- Monitoring volcanic inflation/deflation for eruption forecasting.
- Detecting and tracking slow-moving landslides.
- Measuring subsidence from groundwater extraction or mining.
- Monitoring glacier flow velocity and ice sheet dynamics.
- Urban subsidence and infrastructure deformation.

## 17. Standards and references

ESA Sentinel-1 mission documentation; JAXA ALOS-2 handbook; NASA ISCE software documentation; ESA SNAP tutorials; Hanssen, *Radar Interferometry: Data Interpretation and Error Analysis*; Bamler & Hartl InSAR principles review; Ferretti et al. PSI methodology. Verify current satellite mission parameters and processing standards.

Practical workflow notes: begin with Sentinel-1 IW SLC data for regional coverage; use precise orbits from ESA/DSO; process with ISCE or MintPy for reproducibility; start with a simple interferogram to assess coherence before committing to time-series processing. For SBAS, select a reference pixel with high coherence and stable behavior (often a rock outcrop or urban area); network design (small baseline subset vs all pairs) trades computational cost against redundancy and error detection. For PSI, coherence threshold ~0.7 is typical but should be tuned per scene; persistent scatterers are often infrastructure points that may reflect building motion rather than ground deformation — validate PS locations against land cover.

## Open Questions

- Which satellite and wavelength (C-band vs L-band vs X-band) is appropriate for the target?
- What temporal and perpendicular baseline constraints are needed for coherence?
- Which processing method (single interferogram vs SBAS vs PSI) suits the application?
- What atmospheric correction strategy is needed (GNSS, weather models, empirical)?
- What validation data (GPS, leveling) is available?
- What are the data access requirements and costs?

## Further Reading

- Hanssen, R.F., *Radar Interferometry: Data Interpretation and Error Analysis* (Kluwer).
- Bamler & Hartl (1998) InSAR principles review.
- Ferretti et al. (2001) PSI methodology.
- ESA Sentinel-1 mission handbook and tutorials.
- Hooper et al. (2012) InSAR time-series processing review.
- Rosen et al. (2000) InSAR tutorial and error sources.
