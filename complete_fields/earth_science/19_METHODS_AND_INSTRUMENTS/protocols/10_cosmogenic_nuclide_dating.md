---
title: "Protocol: Cosmogenic Nuclide Dating"
authoring_agent: AG-FIN9
date: 2026-11-25
method: cosmogenic_nuclide_dating
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/10_cosmogenic_nuclide_dating.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Cosmogenic Nuclide Dating


## 1. Purpose

Cosmogenic nuclide dating measures the accumulation of rare isotopes produced by cosmic-ray interactions in rocks and soil to determine exposure ages — the time a surface has been exposed to cosmic rays. Commonly used nuclides include ¹⁰Be (quartz), ²⁶Al (quartz), ³⁶Cl (whole rock or calcite), and ²¹Ne. Applications include dating glacial moraines, fault scarps, landslides, fluvial terraces, and erosion rates over ~10³–10⁷ year timescales.

## 2. Physical/chemical principle

High-energy cosmic-ray neutrons collide with target atoms (O, Si in quartz; Ca in calcite) producing cosmogenic nuclides. Production rates scale with latitude/altitude/elevation (atmospheric shielding) and decrease exponentially with depth (attenuation length ~160 g/cm² for neutron spallation; muons dominate at >2–3 m depth). The measured nuclide concentration, corrected for inheritance and erosion, yields an exposure age. Production rate calibration uses independently dated surfaces; scaling schemes (Lal-Stone, Lifton-Sato-Dunai, CREp, etc.) account for geomagnetic and atmospheric effects.

## 3. Instrumentation

- Accelerator mass spectrometer (AMS) for ¹⁰Be/²⁶Al (and ³⁶Cl, ²¹Ne where available)
- Sample preparation: crushing, sieving (quartz ~250–1000 µm), magnetic separation, heavy-liquid density separation, HF etching to remove feldspar and weathered rims, final quartz purity check
- Chemical processing: HF digestion of quartz in Teflon vessels, ion-exchange chromatography for Be/Al separation, target preparation (BeO or Al₂O₃ on Ag or Cu cathodes)
- Scaling calculators: CRONUS-Earth calculators, online calculators with chosen production-rate scheme
- GPS/GNSS for sample elevation; topographic shielding measurements

## 4. Required materials

Rock sample (~1–5 kg per sample for quartz; more for low-concentration samples); crushing and grinding equipment; heavy liquids; Frantz separator; HF and HNO₃/HCl acids (sub-boiled, ultra-clean); ion-exchange resins (AG50W-X8 cation, AG1-X8 anion for Be/Al chemistry); AMS cathodes; blanks and reference materials (e.g., NIST SRM 4325, KNSTD Be-11/12 for ¹⁰Be; Al standards).

## 5. Sampling procedure

1. Select flat, horizontal surfaces (boulders, bedrock, terraces) free of evidence of prior exposure, cover, or erosion; avoid fractured, weathered, or lichen-covered material where possible.
2. Measure sample location (GPS), elevation, and topographic shielding (horizon survey or total station).
3. Chisel or drill sample from the top ~2–5 cm of the surface; collect 1–5 kg of rock.
4. Record lithology, surface geometry, sample depth below surface, evidence of erosion/exhumation, snow cover history, and vegetation.
5. For burial dating, collect samples from depth profile or paired nuclides (e.g., ¹⁰Be/²⁶Al ratio).
6. Transport in clean bags; avoid contamination with other samples.

## 6. Calibration

- AMS calibration with reference materials (KNSTD Be-11/12 for ¹⁰Be; ICN Al standards for ²⁶Al); monitor machine blank and standard reproducibility.
- Production rate calibration: use CRONUS primary calibration sites (e.g., CRONUS-Earth sites in Antarctica, California, etc.) or laboratory-specific calibration from independently dated surfaces.
- Correct for atmospheric depth using sample elevation and barometric pressure; apply latitude/longitude-dependent scaling.
- Correct for topographic shielding and sample geometry (self-shielding negligible for boulders).

## 7. Measurement procedure

1. Crush sample to <1 cm, then grind to sand (~250–500 µm).
2. Separate quartz: magnetic separation to remove Fe-bearing minerals; heavy liquid to remove lighter/heavier fractions; HF etch (e.g., 5–10% HF for 20–60 min under agitation, repeated) to dissolve feldspar and remove α-affected outer layer.
3. Verify quartz purity (>99%) by microscopy or FTIR.
4. Dissolve purified quartz in HF in clean Teflon vessels (e.g., ~1 g quartz in ~10 mL HF for ~24–48 h at ~100°C).
5. Separate Be and Al by ion-exchange chromatography: cation exchange for Be (AG50W-X8), anion exchange for Al (AG1-X8), with Fe/Ti removal steps.
6. Convert Be/Al to oxide targets (BeO on Ag, Al₂O₃ on Cu or Ag).
7. Load targets into AMS; measure ¹⁰Be/⁹Be and/or ²⁶Al/²⁷Al ratios; compare to standards.

## 8. Data recording

- Sample ID, lithology, GPS coordinates, elevation, topographic shielding factor, sample thickness, processing yield, AMS ratio, normalized concentration (atoms/g quartz), production rate used (with scaling scheme and calibration site), calculated exposure age with uncertainties (internal + external).

## 9. Data processing

- Calculate nuclide concentration: atoms/g quartz, corrected for AMS blank and standard normalization.
- Compute local production rate: reference production rate × scaling factor (LSDn, LSDnl, CREp, etc.) × topographic shielding.
- For simple exposure: age = N / P (assuming zero erosion). For erosion: solve N = P/(λ+ρε/Λ) with λ≈0 (stable nuclides, λ for ¹⁰Be decay ~4.997×10⁻⁷/yr negligible on <1 Myr timescales).
- For burial dating: use paired nuclides (e.g., ¹⁰Be/²⁶Al) and known-burial-depth attenuation.
- Propagate uncertainties including production rate (~5–8%), AMS measurement, topographic shielding, and erosion assumptions.

## 10. Interpretation

Exposure age = time since surface was first exposed to cosmic rays. Inheritance from prior exposure must be evaluated (e.g., for glacial erratics, inheritance can be significant — use paired nuclides or statistical models). Erosion rates inferred where age vs. elevation/position data exist. Burial ages from paired-nuclide ratios for sediment accumulation or cave deposits.

## 11. Uncertainty and error sources

Production rate calibration (~5–8% systematic); scaling scheme choice; topographic shielding measurement; sample geometry; inheritance; erosion rate assumptions; AMS measurement precision (~2–5%); chemical yield; quartz purity (feldspar contamination adds Al and affects ²⁶Al). External uncertainties typically ~10–15%.

## 12. Quality control

- Process blanks (quartz-free reagents) through full chemistry; monitor AMS machine blanks.
- Analyze reference materials alongside unknowns each batch.
- Verify quartz purity (>99%) before dissolution.
- Replicate samples from same outcrop where possible.
- Check for inheritance using paired nuclides or independent age constraints.

## 13. Safety

HF digestion requires specialist training, fume hood, face shield, acid-resistant PPE, and calcium gluconate gel. Heavy liquids (methylene iodide, sodium polytungstate) are toxic — use in ventilated area with gloves. AMS sample prep in clean lab with laminar flow to minimize contamination. No radiation hazard from stable nuclides.

## 14. Limitations

Requires quartz (for ¹⁰Be/²⁶Al) or suitable target mineral; samples with complex exposure/burial histories require paired nuclides or model assumptions; production rate calibration depends on scaling scheme choice; inheritance problematic for rapidly exhumed or recycled material; erosion rate must be assumed or independently constrained; not suitable for very young surfaces (<~1 ka) or very old (>~5 Ma) depending on nuclide and erosion regime.

## 15. Applications

Glacial chronology (moraines, erratics); fault scarp dating; landslide and rock-avalanche dating; fluvial terrace and incision-rate studies; burial dating of cave sediments and lava tubes; erosion rate studies; calibration of other dating methods.

## 16. Example investigations

- Dating last-glacial-maximum moraines to constrain ice-sheet extent and retreat.
- Dating offset alluvial fans or fault scarps for slip-rate estimates.
- Dating landslide deposits for hazard assessment.
- Burial dating of cave sediments using ¹⁰Be/²⁶Al profiles.

## 17. Standards and references

Balco et al. CRONUS-Earth calibration papers; Lal-Stone scaling; Lifton-Sato-Dunai (LSD) scaling scheme; CREp calculator documentation; Granger & Muzikar burial dating methods. Standard reference materials: KNSTD Be-11/12, NIST SRM 4325 (Be), ICN Al-2/3 (Al). Verify current AMS facility procedures and blank levels.

## Open Questions

- Which AMS facility will perform measurements, and what are their blank levels and reference materials?
- Which production-rate scaling scheme and calibration site set are appropriate for the study region?
- Are paired nuclides needed for burial dating or inheritance correction?
- What erosion-rate assumptions are justified for the target landforms?

## Further Reading

- Balco, G. (2017) "Production rate calculations for cosmic-ray-muon-produced ¹⁰Be and ²⁶Al".
- Granger & Muzikar (2001) cosmogenic nuclide burial dating.
- Gosse & Phillips (2001) review of terrestrial in-situ cosmogenic nuclides.
- CRONUS-Earth website documentation and calculators.
- Lal (1991) original scaling relations; Lifton et al. (2014) LSD scheme.
