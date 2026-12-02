---
title: "Protocol: \u2074\u2070Ar/\u00b3\u2079Ar Geochronology"
authoring_agent: AG-FIN9
date: 2026-11-25
method: ar_ar_geochronology
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/08_ar_ar_geochronology.md
document_type: document
last_reviewed: 2026-11-25
---

# Protocol: ⁴⁰Ar/³⁹Ar Geochronology

## 1. Purpose

⁴⁰Ar/³⁹Ar geochronology determines the age of K-bearing minerals (typically biotite, hornblende, muscovite, sanidine, plagioclase) and volcanic rocks. It measures the ratio of radiogenic ⁴⁰Ar accumulated from ⁴⁰K decay to ³⁹Ar produced by neutron irradiation of ⁴⁹K. The technique is the standard for dating volcanic rocks and thermal metamorphic events from ~100 ka to ~4 Ga.

## 2. Physical/chemical principle

Potassium decays to argon: ⁴⁰K→⁴⁰Ar via electron capture (branch ~10.5%, λ_ε) and ⁴⁰K→⁴⁰Ca via β-decay. During reactor irradiation, fast neutrons convert ³⁹K to ³⁹Ar via ³⁹K(n,p)³⁹Ar (the "proxy" isotope for potassium), while ⁴⁰Ar produced by ⁴⁰K(n,p)⁴⁰Ar is a reactor artifact that must be corrected. Interference reactions from Ca and Cl also produce minor Ar isotopes requiring correction.

t = (1/λ) ln(1 + J·(⁴⁰Ar*/³⁹Ar_K))

where J is the neutron fluence parameter determined from co-irradiated fluence monitor minerals of known age (e.g., Fish Canyon sanidine, Alder Creek sanidine, Rb-Sr biotite standards). Corrections include atmospheric argon (using ³⁶Ar), trapped/excess argon, and chlorine-derived ³⁸Ar interference.

## 3. Instrumentation

- Research nuclear reactor or nuclear reactor irradiation facility (external service typical)
- Double-vacuum resistance furnace or CO₂ laser extraction line coupled to a mass spectrometer
- Multi-collector noble gas mass spectrometer (e.g., Nu Instruments Noblesse, Thermo Helix) with static or dynamic peak measurement
- Clean laboratory with extraction line bake-out capability
- Reference/monitor minerals: Fish Canyon sanidine (FCs), Alder Creek sanidine (ACs), sanidine standards
- Micromilling/drilling equipment for in-situ sampling where used
- Data reduction software (e.g., ArArCALC, Mass Spec, or commercial packages)

## 4. Required materials

Fresh, unaltered rock or mineral separate (typically 0.1–5 mg per analysis); irradiated in sealed quartz or Ni capsules with monitor minerals and K/Ca salts for interference correction; HF acid for cleaning; reagents for mineral separation (heavy liquids, magnetic separator); flux monitors.

## 5. Sampling procedure

1. Collect fresh, unweathered rock; avoid altered, fractured, or glassy-altered material prone to Ar loss.
2. Crush and sieve; separate target minerals by heavy liquids and magnetic separation.
3. Hand-pick euhedral, inclusion-free grains; avoid grains with alteration rims.
4. Weigh grains (typically 0.1–5 mg) into numbered Sn or Cu foil capsules.
5. Package samples and monitor minerals together in irradiation capsules; include K/Ca correction salts.
6. Submit for reactor irradiation (typically 6–48 h depending on desired ⁴⁰Ar* production); record irradiation position and duration.
7. After decay period (~weeks to months for interfering reactions), load capsules into extraction line.

## 6. Calibration

- Co-irradiate fluence monitors of known age (FCs ≈ 28.2–28.3 Ma commonly used value; verify against your chosen decay-constant/standard convention).
- Compute J for each sample position from monitor analyses.
- Correct for interfering reactions: ³⁹Ar from ³⁷Cl(n,γ)³⁸Ar? The standard corrections: ³⁶Ar(n,nα?) — practically: correct ³⁹Ar for ³⁷Cl(n,p?) reaction products using K/Ca salts, and ⁴⁰Ar for ⁴⁰K(n,p)⁴⁰Ca using CaF₂ or K-glass salts.
- Blank corrections for extraction line and mass spectrometer.

## 7. Measurement procedure

1. Bake extraction line at 200–300°C for 24–72 h to reduce blanks.
2. Degas/sample furnace and blanks; measure system blanks.
3. Heat sample stepwise or incrementally (e.g., 10–30 steps) or fuse in single step; each step's gas is expanded into the mass spectrometer.
4. Measure isotopes ⁴⁰Ar, ³⁹Ar, ³⁸Ar, ³⁷Ar, ³⁶Ar simultaneously or sequentially.
5. Repeat for all samples; analyze monitors at same conditions.
6. Correct each step for blanks, atmospheric argon (³⁶Ar), and interference reactions.
7. Calculate apparent ages per step using the J value; construct age spectra or isochrons.

## 8. Data recording

- Sample ID, mineral separate, grain count/weight, irradiation capsule/position/duration, monitor analyses, J value, blank levels.
- Per-step isotope ratios, corrected ⁴⁰Ar*/³⁹Ar, apparent ages with 2σ uncertainties, % atmospheric contamination, K/Ca and K/Cl ratios.
- Age spectra, plateau ages, inverse isochron results, total fusion ages.

## 9. Data processing

- Apply blank subtraction and atmospheric correction using measured ³⁶Ar.
- Apply interference corrections derived from K/Ca and K/Cl salts.
- Compute J for each monitor; interpolate J across irradiation positions.
- Calculate step ages: t = λ⁻¹ ln[1 + J·(⁴⁰Ar*/³⁹Ar_K)].
- Identify plateau segments (consecutive steps within 2σ) and evaluate isochrons (³⁶Ar/⁴⁰Ar vs ³⁹Ar/⁴⁰Ar) for trapped component.

## 10. Interpretation

Plateau or isochron age = cooling/crystallization age for volcanic minerals, or cooling age through closure temperature (biotite ~300–350°C, hornblende ~450–550°C, muscovite ~350–425°C; values approximate and composition-dependent). Discordant spectra indicate partial Ar loss, excess Ar, or mixed domains. Total fusion age approximates crystallization if unaltered.

## 11. Uncertainty and error sources

J-value uncertainty (typically ~0.5–1%); decay constant uncertainty (~0.1%); mass discrimination; atmospheric correction uncertainty; interference correction accuracy; neutron fluence gradients across capsules; sample heterogeneity. Report 2σ including systematic (J) and analytical components.

## 12. Quality control

- Analyze fluence monitors at regular intervals; check J reproducibility.
- Monitor blanks (<1% of sample signal ideally).
- Replicate analyses of homogeneous separates.
- Verify interference corrections with K/Ca and K/Cl salts each irradiation.
- Compare results with independent chronometers (U-Pb zircon, K-Ar) where possible.

## 13. Safety

Irradiated samples remain radioactive (⁴²Ar? no — residual ⁶⁰Co-type activation is minimal for Ar systems, but capsules may contain activated impurities). Handle irradiated materials with tongs behind shielding until decay; follow facility radiation-safety protocols. HF cleaning requires fume hood, face shield, and acid-resistant PPE. Furnace/extraction line operates at high temperature — burn and pinch hazards; use appropriate gloves and eye protection.

## 14. Limitations

Requires K-bearing minerals; young/low-K samples yield imprecise ages; alteration and Ar loss bias ages young; trapped/excess argon (common in low-K phases, plagioclase, glass) biases old; reactor access required (typically via external labs); closure temperatures below those of U-Pb system mean ⁴⁰Ar/³⁹Ar dates cooling, not crystallization, for slowly cooled terranes.

## 15. Applications

Volcanic ash-bed dating and tephrochronology; cooling histories of metamorphic terranes; fault slip dating; meteorite exposure studies; lunar/regolith chronology; calibration of other chronometers.

## 16. Example investigations

- Dating Quaternary tephra layers to correlate marine and terrestrial archives.
- Constraining exhumation/cooling rates of orogenic belts via biotite and hornblende step-heating.
- Dating fault gouge or pseudotachylyte for seismic slip timing studies.

## 17. Standards and references

McDougall & Harrison, *Geochronology and Thermochronology* (Wiley, 1999) — standard reference. Kuiper et al. on Fish Canyon sanidine age. Renne et al. on decay constants and standard ages. Laboratory-specific SOPs for irradiation and reduction. (Verify standard ages against the decay-constant convention in use — values vary by ~1% between conventions.)

Common pitfalls and troubleshooting: atmospheric correction failures when ³⁶Ar is dominated by non-atmospheric components; Cl-derived interference in altered or hydrothermal samples; excess Ar in low-K phases (plagioclase, glass, pumpellyite); Ar loss producing staircase spectra rather than plateaus; J-value uncertainty dominating total error for young samples; monitor mineral alteration or inhomogeneity biasing J. For young samples (<1 Ma), increase sample mass, choose high-K phases, and consider single-crystal fusion or UV laser extraction to minimize blank contributions.

For step-heating data, evaluate plateau definitions consistently — a common criterion requires ≥3 consecutive steps within 2σ of the plateau mean, containing >50% of total ⁴⁰Ar*. Inverse isochrons (³⁶Ar/⁴⁰Ar vs ³⁹Ar/⁴⁰Ar) are preferred over plateau ages when trapped components are suspected, as they yield both age and initial ⁴⁰Ar/³⁶Ar simultaneously.

## Open Questions

- Which fluence monitor and standard-age convention does this repository's analytical partner use?
- Are there in-house reactor irradiation arrangements or is all work outsourced?
- Target age range for planned studies — determines whether step-heating or total-fusion is appropriate?

## Further Reading

- McDougall & Harrison (1999), *Geochronology and Thermochronology*.
- Ar-Ar REDUX / ArArCALC software documentation and worked examples.
- Turner (1971) foundational ⁴⁰Ar/³⁹Ar method papers.
- Renne et al. papers on K-Ar and Ar-Ar decay constants and standardization.
