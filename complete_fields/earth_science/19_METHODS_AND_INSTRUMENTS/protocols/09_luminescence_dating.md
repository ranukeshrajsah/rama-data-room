---
title: "Protocol: Luminescence Dating (OSL/IRSL/TL)"
authoring_agent: AG-FIN9
date: 2026-11-25
method: luminescence_dating
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/09_luminescence_dating.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Luminescence Dating (OSL/IRSL/TL)

## 1. Purpose

Luminescence dating determines the time since mineral grains (typically quartz or feldspar) were last exposed to light (optically stimulated luminescence, OSL; infrared stimulated luminescence, IRSL) or heated (thermoluminescence, TL). It dates sediment burial, heated materials (pottery, burnt flint, volcanic rocks), and bleached surfaces from ~100 years to ~300 ka depending on dose rate and mineral.

## 2. Physical/chemical principle

Natural ionizing radiation (α, β, γ from U/Th/K decay chains and cosmic rays) creates electron-hole pairs in quartz and feldspar crystal lattices. Electrons are trapped at defects; heat or light stimulation releases them, producing luminescence proportional to the accumulated radiation dose. The equivalent dose (De) is measured by comparing the natural luminescence signal to laboratory-generated signals after known regenerative doses. Age = De / dose rate. Dose rate combines contributions from sediment radioactivity (U, Th, K), cosmic rays, and water content.

## 3. Instrumentation

- Luminescence reader with stimulation sources: blue/green LEDs (OSL), infrared diodes/laser (IRSL), heating elements (TL), and detection via photomultiplier tube with appropriate filters (U340 or similar for quartz OSL; IRSL detection filters differ).
- Radioassay equipment: gamma spectrometer or high-resolution HPGe detector, or neutron activation; some labs use ICP-MS for U/Th/K.
- Sample preparation: subdued red-light or amber-safe laboratory, 10% HCl and 30% H₂O₂ for organic removal, HF etching for quartz (outer layer removal to eliminate α-dosed rim), heavy-liquid density separation (sodium polytungstate ~2.62 g/cm³ for quartz; ~2.7–2.8 for K-feldspar).
- Dose rate calculators/software (e.g., ADELE, AGE, DRAC, or lab-specific spreadsheets).

## 4. Required materials

Sediment core or block sample; sample tubes; safelight conditions; HCl, H₂O₂, HF (with full PPE — HF requires calcium gluconate gel and specialist training); sodium polytungstate; stainless steel or Al cups for radioassay; calibration sources/dose references; control samples (e.g., bleached and known-age sediments).

## 5. Sampling procedure

1. Collect sediment cores or blocks in opaque, light-tight sampling tubes (steel or PVC) pushed horizontally into freshly exposed sediment faces or extracted from cores. Never expose samples to sunlight.
2. Record sample depth, lithology, moisture, grain size, and stratigraphic context immediately.
3. Collect a dose-rate subsample (~300 g) sealed in airtight container; note water content — measure at collection.
4. For heated materials (pottery), collect whole sherds or fragments; wrap in opaque material.
5. Transport and store in darkness at stable temperature.
6. In lab, under safelight, open tubes and sieve to target grain size (quartz ~180–250 µm; feldspar ~90–250 µm).

## 6. Calibration

- Calibrate reader with known-dose sources or calibration quartz/feldspar.
- Check reader stability daily with check sources.
- Radioassay calibrate with certified reference materials (e.g., IAEA or NIST soil standards) or use published conversion factors for ICP-MS/U/Th measurements.
- Water content correction uses field-measured moisture (or saturation estimates with documented assumptions).

## 7. Measurement procedure

1. Under safelight, pretreat sediment: remove carbonates (HCl), organics (H₂O₂), and for quartz etch with HF to remove α-affected outer layer; separate target minerals.
2. Mount grains as monolayer on aluminium discs or in single-grain aliquots for single-grain SAR.
3. Measure natural signal (Ln) — typically first 0.1–0.4 s of OSL decay for fast-component quartz; select appropriate signal integration window.
4. Run single-aliquot regenerative dose (SAR) protocol: regenerative doses bracketing natural, test dose for sensitivity correction, preheat (e.g., 200–260°C for 10 s for quartz OSL), cutheat where required, recycle ratio test, recuperation and residual checks.
5. Fit dose-response curve (exponential, linear, or saturating exponential plus linear); calculate De with appropriate uncertainty (typically 5–10%).
6. For feldspar IRSL, use post-IR IRSL protocols to reduce anomalous fading effects.

## 8. Data recording

- Sample ID, depth/context, grain size, mineral, number of aliquots/grains, De distribution statistics (central age model, minimum age model), dose-rate components (U, Th, K concentrations, water content, cosmic dose), calculated age with 2σ.
- Record rejection rates (recuperation, recycling, test-dose error) and overdispersion values.

## 9. Data processing

- Correct measured beta/gamma dose rates for water attenuation and grain-size effects.
- Sum U/Th series contributions via standard conversion factors (or measure disequilibrium where relevant — e.g., young sediments or U uptake).
- Fit De distributions with appropriate age models (central age, minimum age model for partially bleached samples, finite mixture where discrete populations suspected).
- Compute age = De / dose rate; propagate uncertainties.

## 10. Interpretation

Age reflects burial time since last light exposure (OSL/IRSL) or heating event (TL). For fluvial/glacial sediments, partial bleaching can yield overestimates — use minimum age models or analyse well-bleached grain populations. For pottery/hearths, age dates last firing above ~400°C. Compare with independent chronologies (radiocarbon, tephra, palaeomagnetism).

## 11. Uncertainty and error sources

Dose rate: U/Th/K measurement precision (~5%), water content assumption, cosmic ray attenuation (depth-dependent), disequilibrium in decay chains. De: counting statistics, dose-response fitting, sensitivity correction, partial bleaching, anomalous fading (feldspar IRSL — apply g-value corrections), thermal transfer. Typical total uncertainty ~10–15%.

## 12. Quality control

- Measure and reject aliquots failing SAR criteria (recycling ratio within ~10%, recuperation <5–10%, test-dose error).
- Analyze known-age control samples each batch.
- Check reader sensitivity drift with check sources.
- Verify dose-rate measurements against certified reference materials.
- Examine De distributions for evidence of partial bleaching or mixed populations.

## 13. Safety

HF etching requires specialist training, calcium gluconate gel on-site, dedicated HF fume hood, and face/eye protection. H₂O₂ and HCl handling requires gloves and eye protection; work under safelight to avoid light exposure of samples (not a personal safety issue but essential for data integrity). Radioassay (if HPGe) involves sealed sources — follow radiation safety protocols.

## 14. Limitations

Effective range ~100 years (young end limited by dose-rate precision) to ~300 ka (quartz OSL saturation); feldspar IRSL extends range but requires fading correction; requires suitable mineral content; partial bleaching biases ages old in rapidly deposited sediments; dose-rate disequilibrium possible in young or U-enriched sediments; does not date materials that were neither bleached nor heated since the event of interest.

## 15. Applications

Quaternary sediment chronology (fluvial, aeolian, glacial, coastal); archaeology (pottery, hearths, burnt flint); geomorphology (landform abandonment, fault scarps); neotectonics (surface rupture dating); luminescence profiling of cores for high-resolution stratigraphy.

## 16. Example investigations

- Dating last-glacial loess sequences to correlate with climate records.
- Establishing burial chronology of coastal barrier/dune systems.
- Dating offset fluvial terraces for slip-rate estimates on active faults.
- Dating pottery sherds or hearth features at archaeological sites.

## 17. Standards and references

Murray & Wintle SAR protocol papers (1999, 2003); Aitken, *An Introduction to Optical Dating* (1998); Duller, *Luminescence Dating: Guidelines on Using Luminescence Dating in Archaeology* (2008); IAEA/technical reports on radioassay. No single universal "standard" — follow lab SOPs and published protocols.

## Open Questions

- Which minerals (quartz OSL, K-feldspar IRSL, or both) suit the target sediment types in this region?
- Are radioassay facilities available in-house or outsourced?
- Does the study require single-grain analysis (partially bleached sediments) or is multi-grain SAR sufficient?

## Further Reading

- Aitken (1998), *An Introduction to Optical Dating*.
- Murray & Wintle (1999), "The single aliquot regenerative dose protocol".
- Duller (2008), luminescence dating guidelines.
- Huntley & Lamothe (2001) on SAR protocol improvements.
- Review papers on feldspar IRSL and anomalous fading corrections.
