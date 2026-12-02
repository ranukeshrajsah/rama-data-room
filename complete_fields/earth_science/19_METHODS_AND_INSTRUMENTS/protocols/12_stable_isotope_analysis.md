---
title: "Protocol: Stable Isotope Analysis (C, O, H, N, S)"
authoring_agent: AG-FIN9
date: 2026-11-25
method: stable_isotope_analysis
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/12_stable_isotope_analysis.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Stable Isotope Analysis (C, O, H, N, S)

## 1. Purpose

Stable isotope analysis measures the ratios of heavy-to-light isotopes (¹³C/¹²C, ¹⁸O/¹⁶O, ²H/¹H, ¹⁵N/¹⁴N, ³⁴S/³²S) in geological, biological, and environmental samples. Applications include paleoclimate reconstruction (carbonates, speleothems, ice cores, foraminifera), provenance studies (strontium, lead), food web ecology, hydrology (water isotopes), and archaeological diet reconstruction.

## 2. Physical/chemical principle

Isotope ratios are measured by isotope ratio mass spectrometry (IRMS) after converting samples to gaseous forms (CO₂ for C and carbonate-O, H₂ for H, N₂ for N, SO₂ or SF₆ for S). Results are reported as δ-values in per mil (‰) relative to international standards (VPDB for carbonates, VSMOW/SLAP for water and biological samples, AIR for N₂, CDT for sulfur). Fractionation during physical and chemical processes produces measurable δ variations that encode temperature, moisture, source, and metabolic information.

## 3. Instrumentation

- Isotope ratio mass spectrometer (IRMS) — dual-inlet or continuous-flow (CF-IRMS with elemental analyzer or gas chromatograph)
- Elemental analyzer (EA) for C/N/H/S; carbonate device (GasBench or Kiel IV) for carbonate δ¹³C and δ¹⁸O
- Autosampler for high-throughput analysis
- Ultra-pure helium carrier gas; reference gases calibrated to international scales
- Sample preparation: microbalance (±1 µg), tin or silver capsules, drying oven, desiccator, microdrill for speleothems, micro-milling for shells/forams

## 4. Required materials

Sample materials (carbonates, organic matter, water, collagen, apatite, soil, tree rings, ice); acid reagents (H₃PO₄ for carbonate δ¹⁸O, HCl for pretreatment); certified reference materials (NBS-19, IAEA-CO-1, USGS-40/41/42, VSMOW/SLAP, IAEA-NO-3, etc.); internal laboratory standards (in-house homogenized materials); blank capsules.

## 5. Sampling procedure

1. For carbonates: sample fresh, unaltered material; avoid recrystallized, weathered, or diagenetically altered zones. For speleothems, drill or micro-mill along growth axis; record depth/distance from top.
2. For organic materials: freeze-dry or oven-dry at ≤60°C; homogenize; avoid contamination with preservatives (document field treatments).
3. For water: collect in clean glass or HDPE bottles with minimal headspace; seal and store cool; record temperature, location, and precipitation context.
4. For bone collagen: extract gelatin following standard protocols; check C:N ratio.
5. Record sample ID, depth/context, lithology, preservation state, and any treatment.

## 6. Calibration

- Two-point calibration using international standards bracketing the sample range (e.g., for carbonates: NBS-19 and LSVEC or IAEA-CO series).
- Verify calibration drift with internal laboratory standards every ~10 samples.
- For water: calibrate with VSMOW, SLAP, and GISP (or current equivalents) via high-temperature conversion or equilibration.
- For N: IAEA-NO-3, USGS-40/41; for S: IAEA-S-1/S-2 or NBS-127.
- Scale-convert δ-values using defined equations for each isotope system.

## 7. Measurement procedure

1. Weigh sample into appropriate capsule (tin for EA combustion, silver for carbonate acid digestion) — typical masses: carbonates ~100–500 µg, organics ~0.5–2 mg, water ~0.5–1 µL equivalent.
2. For carbonate δ¹³C/δ¹⁸O: react with H₃PO₄ at 70–90°C in Kiel device; measure evolved CO₂.
3. For organic δ¹³C/δ¹⁵N: combust in EA at ~1000°C with He/O₂ carrier; chromatographically separate N₂ and CO₂; measure by CF-IRMS.
4. For water δ²H/δ¹⁸O: equilibrate with H₂ or CO₂ (high-temp conversion) and measure.
5. For each sample, measure sample gas and bracketing reference gases; correct for blank and scale.
6. Replicate analysis: ~10% of samples in duplicate; standards every ~10 samples.

## 8. Data recording

- Sample ID, material type, sample mass, preparation method, raw isotope ratios, δ-values (‰) with 1σ/2σ precision, standard used for scale calibration, internal standard reproducibility.

## 9. Data processing

- Convert raw ratios to δ-values: δ = [(R_sample/R_standard) − 1]×1000.
- Apply scale normalization (two-point linear correction between primary standards).
- Correct for blank contribution and any memory effects.
- For carbonate δ¹⁸O, convert to temperature using established paleotemperature equations (e.g., Kim & O'Neil for calcite, or species-specific equations for foraminifera).
- Report results relative to appropriate standard (VPDB for carbonates, VSMOW for water/biological, AIR for N₂, CDT for S).

## 10. Interpretation

δ¹³C and δ¹⁸O in carbonates record temperature and hydrological conditions (with vital effects and diagenetic overprints); speleothem δ¹⁸O records monsoon/temperature; foraminiferal δ¹⁸O records SST and ice volume; water isotopes record moisture source and temperature; δ¹⁵N records trophic level and nitrogen cycling; δ¹³C in organics records diet (C₃ vs C₄) and metabolic pathway. Interpretation requires knowledge of fractionation factors and potential diagenetic alteration.

## 11. Uncertainty and error sources

Instrumental precision (~0.1–0.3‰ for δ¹³C, ~0.1–0.2‰ for δ¹⁸O, ~0.5–2‰ for δ²H depending on method); sample heterogeneity; preparation contamination; scale calibration drift; vital effects (biological fractionation); diagenetic alteration; reservoir effects. Typical external reproducibility ~0.2–0.5‰ for carbonates.

## 12. Quality control

- Analyze certified reference materials bracketing sample range; verify within certified uncertainty.
- Analyze internal laboratory standards every ~10 samples; track drift.
- Replicate ~10% of samples in duplicate; check reproducibility.
- Blank capsules to monitor background.
- Verify sample preparation doesn't introduce isotopic fractionation (e.g., incomplete combustion, acid fractionation).

## 13. Safety

Standard acid and sample handling precautions; HF not typically required for isotope work but may be used for silicate dissolution — requires specialist training. IRMS uses high-purity He and H₂ (flammable) — ensure gas leak detection and ventilation. No radiation hazard.

## 14. Limitations

δ-values are relative measurements requiring careful scale calibration; vital effects can dominate biological samples; diagenetic alteration can overprint primary signals (especially carbonates); water isotope analysis requires careful sampling to avoid evaporation fractionation; mass-dependent fractionation laws have uncertainties; interpretation requires independent constraints on temperature, moisture, or source.

## 15. Applications

Paleoclimate (speleothems, foraminifera, ice cores, tree rings, varves); archaeology (diet, migration, provenance); hydrology (groundwater, precipitation, surface water); food web ecology; atmospheric science; forensics.

## 16. Example investigations

- Speleothem δ¹⁸O records for monsoon intensity and temperature reconstruction.
- Foraminiferal δ¹⁸O/δ¹³C for SST and productivity records.
- Tree-ring δ¹³C/δ¹⁸O for drought and atmospheric CO₂ history.
- Water isotope hydrology for groundwater recharge and evaporation studies.
- Bone collagen δ¹³C/δ¹⁵N for paleodiet reconstruction.

## 17. Standards and references

Coplen et al. isotope reference materials; Brand et al. reference gas calibration; Kim & O'Neil (1997) calcite-water fractionation; McDermott et al. speleothem isotope applications; IAEA technical reports on isotope standards. Verify current standard values and calibration scales.

Fractionation factors and paleotemperature equations are sample- and species-specific: the calcite–water fractionation of Kim & O'Neil applies to inorganic calcite and many biogenic carbonates, but aragonitic or high-Mg calcite samples, and foraminifera with vital effects, may require species- or site-specific calibrations. Speleothem δ¹⁸O records primarily reflect rainfall amount and moisture source rather than temperature directly; interpret jointly with δ¹³C, trace elements, and independent climate proxies. Always report which fractionation equation and standard scale was used, since different published equations can differ by several tenths of a per mil — comparable to the climatic signal of interest.

## Open Questions

- Which isotope systems (δ¹³C, δ¹⁸O, δ²H, δ¹⁵N, δ³⁴S) are needed for the target materials?
- Which sample preparation protocols are appropriate for the sample types (carbonate, organic, water, collagen)?
- Which reference materials and calibration scales does the analytical facility use?
- Are there vital-effect or diagenetic corrections needed based on sample type and preservation?

## Further Reading

- Hoefs, *Stable Isotope Geochemistry* (Springer).
- Criss, *Principles of Stable Isotope Distribution*.
- Coplen et al. (2006) isotope reference materials review.
- IAEA isotope hydrology technical documents.
- Palaeoclimate applications: McDermott (2004) speleothem review.
