---
title: "Protocol: Radiocarbon (\u00b9\u2074C) Dating"
authoring_agent: AG-FIN9
date: 2026-11-25
method: c14_dating
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/11_c14_dating.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: Radiocarbon (¹⁴C) Dating

## 1. Purpose

Radiocarbon dating determines the age of organic materials (bone, charcoal, wood, shells, peat, collagen) from the decay of ¹⁴C, a cosmogenic radionuclide with a half-life of 5,730 years (Libby half-life convention for conventional ages). Effective range ~100–50,000 years. Essential for Quaternary geology, archaeology, paleoclimate, and forensic/paleoenvironmental studies.

## 2. Physical/chemical principle

Cosmic-ray-produced neutrons convert atmospheric ¹⁴N to ¹⁴C, which enters the carbon cycle and is incorporated into living organisms. After death, ¹⁴C decays by β⁻ emission to ¹⁴N with λ = 1.2097×10⁻⁴ yr⁻¹ (half-life 5,730 yr, Cambridge half-life; mean life ~8,267 yr). The measured ¹⁴C/¹²C ratio relative to a modern standard defines F¹⁴C = (¹⁴C/¹²C)_sample / (¹⁴C/¹²C)_modern. Conventional radiocarbon age = −8033·ln(F¹⁴C). Calibration against dendrochronology and other independent archives converts conventional ages to calendar ages (IntCal, SHCal, Marine curves).

## 3. Instrumentation

- Accelerator mass spectrometer (AMS) — current standard; measures ¹⁴C/¹²C directly; requires ~0.1–1 mg carbon
- Liquid scintillation counter (LSC) or gas proportional counter (GPC) — legacy techniques requiring grams of carbon; still used for some applications
- Graphitization line (for AMS): CO₂→graphite conversion on Fe or Co catalyst
- Elemental analyzer or manual combustion for carbon extraction
- Calibration standards: NIST oxalic acid (OX-I, OX-II), secondary standards (e.g., ANU sucrose, IAEA C2/C3), process blanks

## 4. Required materials

Sample material: charcoal, wood, bone collagen, shell carbonate, peat, macrofossils (~1–10 g for AMS, ~10–50 g for LSC/GPC); 10% HCl and H₂O₂ for pretreatment (carbonates, organics); for bone: collagen extraction (demineralization in HCl, gelatinization); for shell: acid etching to remove outer layers; for wood: alpha-cellulose extraction; ultraclean reagents; reference and blank materials.

## 5. Sampling procedure

1. Select material directly associated with the event of interest (short-lived species preferred for precision; avoid old wood effect using twiglets, seeds, short-lived plants).
2. Collect ~1–10 g (AMS) or more (LSC) of clean, uncontaminated material; avoid roots, sediment, and modern contaminants.
3. For bone: prefer dense cortical bone; record species, element, preservation.
4. For shell: remove exterior surface by etching or scraping; record species and environment (marine vs freshwater — affects reservoir correction).
5. Record exact stratigraphic/depth context, depositional environment, and potential reservoir effects (marine, freshwater, limestone-derived carbon).
6. Dry and store in clean containers; avoid contamination with preservatives (except documented field treatments).

## 6. Calibration

- AMS: normalize to OX-I/OX-II standards; report δ¹³C-corrected ratios; apply fractionation correction (δ¹³C = −25‰ standard).
- LSC/GPC: use oxalic acid standards and background-corrected net counts.
- Calibration curves: IntCal20 (Northern Hemisphere terrestrial), SHCal20 (Southern Hemisphere), Marine20 (marine); verify current versions.
- Reservoir corrections: marine reservoir (ΔR) for marine shells; hardwater effect for freshwater limestone settings — use local ΔR values where available.

## 7. Measurement procedure

1. Pretreat sample according to material type:
   - Charcoal/wood: acid-alkali-acid wash to remove humics and carbonates; optionally extract alpha-cellulose.
   - Bone: demineralize in HCl, extract gelatin, lyophilize; check %C, %N, C:N ratio (acceptable ~2.9–3.6).
   - Shell: etch with dilute HCl to remove outer ~10–20% surface.
2. Convert sample carbon to CO₂ (combustion or acid dissolution of carbonate) or directly to graphite.
3. For AMS: graphitize CO₂ on Fe/Co catalyst (e.g., Fe powder reduced from Fe₂O₃, H₂ atmosphere); press graphite into Al or Cu cathodes.
4. Measure ¹⁴C/¹²C and ¹³C/¹²C ratios by AMS; normalize and correct for machine blank.
5. For LSC/GPC: convert sample to benzene or CO₂ gas; count β activity over extended counting periods (days to weeks).

## 8. Data recording

- Sample ID, material type, pretreatment method, %C yield, C:N (bone), δ¹³C, F¹⁴C or conventional age with 1σ/2σ uncertainty, calibration curve used, calibrated age range (95.4% probability), reservoir correction applied.

## 9. Data processing

- Compute F¹⁴C = normalized ¹⁴C/¹²C ratio / standard ratio.
- Conventional age = −8033·ln(F¹⁴C); apply δ¹³C fractionation correction.
- Calibrate using appropriate curve (IntCal/SHCal/Marine) via software (OxCal, CALIB, Bchron); report calendar age ranges.
- Apply reservoir corrections where needed (marine ΔR, hardwater effect).
- For Bayesian sequences, combine multiple dates with stratigraphic ordering constraints.

## 10. Interpretation

Age dates the death of the organism (cessation of carbon exchange). For charcoal, dates burning event; for bone, dates death of animal; for shell, dates shell formation (requires reservoir correction). Calibration converts to calendar age. Old-wood effect can make charcoal dates too old if long-lived species used — prefer short-lived material.

## 11. Uncertainty and error sources

Measurement precision (~0.3–1% for AMS, better for older samples); calibration curve uncertainty; reservoir effects (marine ΔR variability, hardwater); contamination (modern carbon makes ages young; old carbon makes them old); pretreatment efficiency; sample size. Typical total uncertainty ±30–50 years for AMS at 1σ for mid-Holocene samples.

## 12. Quality control

- Process blanks (phthalic acid or similar) with each batch; reject samples with blank levels >~0.5% modern carbon.
- Analyze secondary standards (e.g., ANU, IAEA) and compare to consensus values.
- Check C:N ratios for bone collagen (acceptable range ~2.9–3.6).
- Verify pretreatment removes contaminants (e.g., check %C yield reasonable for material).
- Replicate samples where precision is critical.

## 13. Safety

HF and strong acids for pretreatment require fume hood, face shield, and acid-resistant PPE. AMS itself involves ionizing radiation sources (¹⁴C, ¹³C beams) — follow facility radiation safety protocols. No sample radioactivity hazard at these levels (¹⁴C specific activity is low).

## 14. Limitations

Effective range ~100 years (recent samples need high-precision AMS or wiggle-matching) to ~50 ka (background-limited); requires organic carbon; carbonate-rich samples without organic matter cannot be dated; marine/freshwater samples require reservoir corrections with associated uncertainty; calibration uncertainty increases for periods with poor wiggle-match resolution (e.g., ~12–10 ka plateau); cannot date materials that exchange carbon with modern reservoirs post-deposition (e.g., poorly preserved bone, shell with recrystallization).

## 15. Applications

Archaeological dating (charcoal, bone, seeds, shell); Quaternary geology (peat, wood, macrofossils); paleoclimate (varves, speleothems with organic matter); forensic science; reservoir-age studies; calibration of other dating methods.

## 16. Example investigations

- Dating charcoal from archaeological hearths and occupation layers.
- Dating bone collagen from paleontological or archaeological sites.
- Dating peat sequences for Holocene climate reconstruction.
- Dating speleothem-associated organic matter for cave chronology.
- Dating marine shell middens with local ΔR correction.

## 17. Standards and references

Reimer et al. IntCal20/SHCal20/Marine20 calibration curves; Stuiver & Polach (1977) conventional age definition; Donahue et al. (1990) on AMS precision; Brock et al. (2010) pretreatment protocols. Verify current calibration curve versions and AMS facility procedures.

Practical notes: AMS requires only ~0.1–1 mg of carbon, so small or precious samples (single seeds, hair, tiny bone fragments) are routinely dated; however, low-carbon samples yield poorer precision. For charcoal, the old-wood effect can bias ages centuries too old — select twiglets, seeds, or short-lived plant material, or date multiple samples to test for the offset. For shells and marine samples, always apply a locally determined ΔR correction where available rather than the global marine curve alone; ΔR can vary by hundreds of years regionally. When reporting results, distinguish between conventional radiocarbon age (BP, Libby half-life) and calibrated calendar age — they are not interchangeable.

## Open Questions

- Which AMS facility will perform measurements, and what are their blank levels and sample requirements?
- Which calibration curve and reservoir correction apply to the study region (IntCal vs SHCal vs Marine; local ΔR)?
- Is the target material suitable for AMS (organic carbon preserved) or is LSC/GPC needed for larger samples?
- Are there stratigraphic constraints for Bayesian calibration?

## Further Reading

- Reimer et al. (2020) IntCal20 calibration.
- Stuiver & Polach (1977) radiocarbon conventions.
- Brock et al. (2010) quality assurance in ¹⁴C dating.
- Donahue et al. (1990) AMS ¹⁴C measurement.
- Taylor (1987) *Radiocarbon Dating* — classic textbook.
