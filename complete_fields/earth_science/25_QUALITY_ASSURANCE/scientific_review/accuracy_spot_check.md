---
title: "Scientific Accuracy Spot-Check — Earth Sciences Corpus"
authoring_agent: AG-TP5
date: 2026-11-25
status: completed
scope: north/earth_science — ~30 treatise files sampled across all 26 content directories (00_MASTER_CONTROL through 26_FINAL_SYNTHESIS)
corpus_id: earth_science
corpus_path: complete_fields/earth_science/25_QUALITY_ASSURANCE/scientific_review/accuracy_spot_check.md
document_type: document
last_reviewed: 2026-11-25
---

# Scientific Accuracy Spot-Check

**Date:** 2026-11-25 · **Reviewer:** AG-TP5 · **Method:** random-ish stratified sample covering every top-level directory; full or near-full reads of equation- and data-dense files; targeted greps for formulas, ages, and magnitudes elsewhere. Checks performed: (1) dimensional plausibility and correctness of governing equations (Darcy, stream power, Glen, van Genuchten/Richards, Penman-style energy budgets, radiative transfer, seismic elastodynamics, etc.); (2) SI units or explicit conversions; (3) geological ages/magnitudes/measurements sanity; (4) mineral formula correctness; (5) core-claim accuracy.






## Files checked (33)

| Dir | File(s) |
|---|---|
| 00 | `master_taxonomy.md` |
| 01 | `laws_and_theories/physical_chemical_laws.md`, `earth_system_cycles/water_cycle.md` |
| 02 | `physical_geology/volcanology_deep/volcanology_physical.md`, `mineralogy/minerals_and_mineral_formation.md`, `sedimentology/sedimentology.md` |
| 03 | `seismology/seismology_and_seismic_waves.md`, `deep_earth/earths_interior.md` |
| 04 | `isotope_geochemistry/isotope_geochemistry.md` |
| 05 | `fluvial/fluvial_geomorphology.md` |
| 06 | `groundwater/groundwater_hydrology_and_aquifers.md` |
| 07 | `physical/physical_oceanography.md` |
| 08 | `climate_science/climate_science.md` |
| 09 | `glaciology/glaciology_and_ice_sheets.md` |
| 10 | `pedology/soil_science_and_pedology.md` |
| 11 | `mass_extinctions/mass_extinctions.md` |
| 12 | `environmental_geology.md` |
| 13 | `tsunamis/tsunami_science.md` |
| 14 | `geodesy/geodesy_and_reference_frames.md` |
| 15 | `petroleum_systems/petroleum_systems_deep.md` |
| 16 | `mathematical_foundations/mathematical_foundations.md` |
| 17 | `planetary_geology/planetary_geology.md` (skimmed via targeted grep) |
| 18 | `himalaya/himalayan_earth_science.md`, `country_profiles/italy.md` |
| 19 | `protocols/07_u_pb_zircon_geochronology.md` |
| 20 | `minerals_extended/minerals_expanded.md` (~15 formulas spot-checked), `time_scale/geological_time_scale.md` (boundary ages) |
| 21 | `natural_disasters/disaster_case_studies.md` |
| 22 | `open_questions_and_frontiers.md` (skimmed) |
| 23 | `graph_expansion/graph_expansion_plan.md` (presence/metadata only — procedural doc) |
| 24 | `foundational_books/foundational_bibliography.md` (presence only — bibliography) |
| 25 | `coverage_audit.md` |
| 26 | `master_glossary.md` (skimmed), `complete_earth_science_synthesis.md` (spot-grep) |

## Issues found

| # | File | Line | Issue | Severity |
|---|------|------|-------|----------|
| 1 | `02_GEOLOGY/mineralogy/minerals_and_mineral_formation.md` | 29 | Diopside formula written **CaMgSiO₄** — correct is **CaMgSi₂O₆** (the same file gives the correct formula at line 144). Factual mineral-formula error. | **Medium** |
| 2 | `03_GEOPHYSICS/seismology/seismology_and_seismic_waves.md` | 141 | Moment-magnitude dyne·cm conversion constant wrong: "Mw = (2/3)log10 M0 − 6.07 for M0 in dyne·cm". Correct constant is ≈ **−10.73** (equivalently (2/3)(log10 M0 − 16.1)); the N·m form given earlier in the same sentence is correct. | **Medium–High** |
| 3 | `03_GEOPHYSICS/seismology/seismology_and_seismic_waves.md` | 149 | Stress-drop conversion wrong: "1–10 MPa (0.1–1 kbar)". 1 kbar = 100 MPa, so 1–10 MPa = **0.01–0.1 kbar** — the parenthetical overstates by 10×. | **Medium** |
| 4 | `03_GEOPHYSICS/seismology/seismology_and_seismic_waves.md` | 71 | "total elastic energy released … ~10²² J for the 1960 Chile Mw 9.5" appears overstated by ~2 orders of magnitude (radiated seismic energy ≈ 10¹⁹ J via the file's own log E = 1.5 Mw + 4.8; total elastic strain energy est. ~10¹⁹–10²⁰ J). | Low–Medium; **expert review** |
| 5 | `09_CRYOSPHERE/glaciology/glaciology_and_ice_sheets.md` | 61 | Worked example error: driving stress τ_d = ρ_i g H sin α for H = 100 m, α = 5° is ≈ **0.078 MPa** (78 kPa), not 0.78 MPa — off by ~10×. | **Medium** |
| 6 | `09_CRYOSPHERE/glaciology/glaciology_and_ice_sheets.md` | 66–68 | Depth-integrated Glen-law velocity formula u_d(z) = (2A/(n+2))(ρg sinα)ⁿ Hⁿ[1−(1−z/H)^{n+1}] is **dimensionally inconsistent**: A·τⁿ is a strain rate (s⁻¹); an extra length factor (H^{n+1} or τ_dⁿ·H) is required for m s⁻¹. Coefficient convention (2/(n+2) vs 1/(n+1)) also depends on the τ_d definition. | **Medium–High**; **expert review** |
| 7 | `08_ATMOSPHERE_AND_CLIMATE/climate_science/climate_science.md` | 104 | Per-ppb radiative efficiencies look wrong: "CH₄ ≈ 0.036 W m⁻² per ppb" and "N₂O ≈ 0.12 W m⁻² per ppb" are ~1–2 orders of magnitude too large (canonical values ≈ 3.6×10⁻⁴ and ≈ 1.7×10⁻³ W m⁻² ppb⁻¹). Units or coefficients likely conflated. | **Medium**; **expert review** |
| 8 | `08_ATMOSPHERE_AND_CLIMATE/climate_science/climate_science.md` | 171 | "Land (~2,000 GtC vegetation + ~1,500 GtC soil)" — vegetation carbon is ~550–650 GtC; ~2,000 GtC is closer to total land carbon (vegetation + soil combined). Reservoir split misstates vegetation. | Low–Medium |
| 9 | `13_NATURAL_HAZARDS/tsunamis/tsunami_science.md` | 83 | "energy of ~10²³ J (roughly equivalent to ~10 gigatons of TNT)" — internally inconsistent (10²³ J ≈ 24,000 gigatons TNT, not 10) and likely overstated vs. published tsunami-energy estimates (~10¹⁷–10¹⁸ J for 2004 Sumatra). | **Medium–High**; **expert review** |
| 10 | `16_MATHEMATICS_AND_COMPUTATION/mathematical_foundations/mathematical_foundations.md` | 38 | Worked Rayleigh-number example arithmetic inconsistent with stated inputs: α g ΔT d³/(κν) with the given values ≈ **1.4×10⁷**, not the stated ≈8.6×10⁷ (conclusion — far supercritical — unaffected). | Low |
| 11 | `16_MATHEMATICS_AND_COMPUTATION/mathematical_foundations/mathematical_foundations.md` | 142 | Darcy's law written q = −(k/μ)∇p omits the gravity term (or head form) yet uses h (head) in the storage equation — minor dimensional/form imprecision. | Low |
| 12 | `01_FOUNDATIONS/laws_and_theories/physical_chemical_laws.md` | 525 | "Earth emits ~390 W m⁻² at ~255 K effective temperature" conflates surface emission (~390 W m⁻² at ~288 K) with TOA emission (~240 W m⁻² at 255 K). | Low |
| 13 | `06_HYDROLOGY/groundwater/groundwater_hydrology_and_aquifers.md` | 38 | Water viscosity "roughly doubling from 20 °C to 5 °C" — actual ratio ≈ 1.5× (1.00 → 1.52 mPa·s). | Low |
| 14 | `07_OCEANOGRAPHY/physical/physical_oceanography.md` | 178 | Gulf Stream transport "30–90 Sv" is on the low side vs. commonly cited ~90–150 Sv at 26°N (though in the defensible range for the current core). | Low; **expert review** |
| 15 | `07_OCEANOGRAPHY/physical/physical_oceanography.md` | 213 | AMOC "~25% of total meridional ocean heat transport" — commonly cited ~15–20% (defensible upper bound). | Low |
| 16 | `04_GEOCHEMISTRY/isotope_geochemistry/isotope_geochemistry.md` | ~184 | Microbial methane δ¹³C "often around −50‰ to −80‰" sits heavy vs. typical biogenic range (~−60 to −110‰); biogenic/thermogenic boundary is fuzzy. | Low |
| 17 | `05_GEOMORPHOLOGY/fluvial/fluvial_geomorphology.md` | 107 | Froude number Fr = U/√(gD) uses ambiguous D (depth vs. grain size); fine for depth but unclear in context of bedforms. | Low |
| 18 | `18_REGIONAL_EARTH_SCIENCE/himalaya/himalayan_earth_science.md` | ~104 | "eight-thousanders … eight in the Nepal Himalaya (…Cho Oyu…)" — Cho Oyu sits on the Nepal–Tibet border and is often counted Tibetan-side; count of 8 for "Nepal Himalaya" is defensible but loose. | Low |
| 19 | `21_CASE_STUDIES/natural_disasters/disaster_case_studies.md` | ~138–146 | Mount St. Helens "debris avalanche ~7.5 km³" — commonly cited ~2.5–3.0 km³ (~7.5 km³ may conflate total edifice loss or include later lahars). | Low–Medium; **expert review** |

## Verified-correct spot checks (mineral formulas, ~25)

Albite NaAlSi₃O₈, anorthite CaAl₂Si₂O₈, orthoclase/sanidine KAlSi₃O₈, diopside CaMgSi₂O₆ (line 144), jadeite NaAlSi₂O₆, hornblende/glaucophane/tremolite/actinolite amphibole formulas, muscovite KAl₂(AlSi₃O₁₀)(OH)₂, biotite, kaolinite Al₂Si₂O₅(OH)₄, montmorillonite, talc Mg₃Si₄O₁₀(OH)₂, serpentine (Mg,Fe)₃Si₂O₅(OH)₄, chlorite, forsterite Mg₂SiO₄/fayalite Fe₂SiO₄, garnet X₃Y₂Si₃O₁₂, zircon ZrSiO₄, beryl Be₃Al₂Si₆O₁₈, cordierite (Mg,Fe)₂Al₄Si₅O₁₈, epidote Ca₂Al₂Fe³⁺Si₃O₁₂(OH), lawsonite CaAl₂Si₂O₇(OH)₂·H₂O, hemimorphite Zn₄Si₂O₇(OH)₂·H₂O, halite NaCl, fluorite CaF₂, gypsum CaSO₄·2H₂O, barite BaSO₄, pyrite FeS₂, chalcopyrite CuFeS₂, sphalerite ZnS, galena PbS, cinnabar HgS, molybdenite MoS₂, pentlandite (Fe,Ni)₉S₈, bornite Cu₅FeS₄, stibnite Sb₂S₃, orpiment As₂S₃, realgar AsS, arsenopyrite FeAsS, pyrrhotite Fe₁₋ₓS, covellite CuS, chalcocite Cu₂S, cassiterite SnO₂, chromite FeCr₂O₄, spinel MgAl₂O₄, rutile/anatase TiO₂, ilmenite FeTiO₃, hematite Fe₂O₃, magnetite Fe₃O₄, corundum Al₂O₃, goethite FeO(OH), periclase MgO, calcite/aragonite CaCO₃, dolomite CaMg(CO₃)₂, magnesite MgCO₃, siderite FeCO₃, smithsonite ZnCO₃, malachite Cu₂CO₃(OH)₂, azurite Cu₃(CO₃)₂(OH)₂, cerussite PbCO₃, anglesite PbSO₄, celestite SrSO₄, anhydrite CaSO₄, alunite KAl₃(SO₄)₂(OH)₆, jarosite KFe₃(SO₄)₂(OH)₆, apatite Ca₅(PO₄)₃(OH,F,Cl), monazite (Ce,La)PO₄, xenotime YPO₄, vivianite Fe₃(PO₄)₂·8H₂O, halides (sylvite KCl, cryolite Na₃AlF₆, carnallite KMgCl₃·6H₂O, atacamite Cu₂Cl(OH)₃), borates/tungstates (borax Na₂B₄O₇·10H₂O, scheelite CaWO₄, wolframite, wulfenite PbMoO₄, vanadinite Pb₅(VO₄)₃Cl), bastnaetite (Ce,La)CO₃F, plus `minerals_expanded.md` spot-checks: sanidine, anorthoclase, oligoclase, kokchetavite, leucite KAlSi₂O₆, analcime NaAlSi₂O₆·H₂O, kalsilite KAlSiO₄, carniegieite NaAlSiO₄, nepheline, sodalite Na₈Al₆Si₆O₂₄Cl₂, nosean, hauyne, lazurite, hardystonite Ca₂ZnSi₂O₇, monticellite CaMgSiO₄, åkermanite Ca₂MgSi₂O₇, opal SiO₂·nH₂O, claudethalite-class entries, clausthalite PbSe, kesterite Cu₂ZnSnS₄, goslarite ZnSO₄·7H₂O. **All correct.**

## Verified-correct equation/age checks

- Darcy, Thiem, Theis, Cooper–Jacob, Hantush leakage, Richards equation, Ghyben–Herzberg (40:1), specific storage — all dimensionally and numerically correct.
- Stream-power law E = K·A^m·S^n, normalized steepness, χ-transform, LEM ∂z/∂t = U − K·A^m·S^n + D∇²z, Shields parameter, Exner equation, Rouse number — correct.
- PREM table (density/velocity jumps at Moho/410/660/CMB/ICB), Clapeyron slopes (+3/−3 MPa/K for 410/660), bridgmanite/magnesiowüstite abundances, inner-core radius ~1220 km and growth ~0.5–1 mm/yr — correct.
- Seismic v_p/v_s = √(2(1−ν)/(1−2ν)) derivation, P-shadow ~103°–143°, S-shadow >103°, core radius ~3480 km (~54%), M₀ = μAD, M_w formula for N·m, log E = 1.5Mw + 4.8 — correct (except noted dyne·cm parenthetical).
- Isotope systems: λ = ln2/t½; half-lives ⁸⁷Rb 48.8 Gyr, ¹⁴⁷Sm ~106 Gyr, ¹⁷⁶Lu ~37.8 Gyr, ²³⁸U 4.468 Gyr, ²³⁵U 0.704 Gyr, ²³²Th 14.05 Gyr; δD ≈ 8δ18O + 10; Δ17O slope 0.528; seawater δ³⁴S +21‰, ⁸⁷Sr/⁸⁶Sr 0.70917 — correct.
- Climate: S₀ = 1361, S₀/4 ≈ 340, α = 0.29, T_eff = 255 K, CO₂ RF ≈ 5.35 ln(C/C₀), 2×CO₂ → 3.7 W/m², Planck λ₀ ≈ −3.2, ECS ~3°C/TCR ~1.8°C, airborne fraction ~44%, OHC ~10²³ J since 1971, thermal expansion ~2×10⁻⁴ K⁻¹, Greenland ~270 / Antarctica ~150 / glaciers ~200 Gt yr⁻¹, SLR 20 cm (1901–2018) — correct.
- Oceanography: seawater ion concentrations, EOS density values, α ≈ 2×10⁻⁴, β ≈ 7.6×10⁻⁴/PSU, sound-speed gradients, Coriolis f(60°) ≈ 1.46×10⁻⁴ s⁻¹, Sverdrup β ≈ 2.3×10⁻¹¹, current transport ranges, AMOC ~15–25 Sv — correct/plausible.
- Cryosphere (beyond issues #5–6): ice densities (917 kg/m³), firn/pore-close-off thresholds, Greenland 7.4 M km³ / 7.4 m SLE, Antarctica 26 M km³ / 58–60 m SLE, sea-ice extent decline ~13%/decade — correct.
- Pedology: texture size classes, field capacity −33 kPa / wilting −1500 kPa, CEC ranges, hydraulic conductivity 10⁻²→10⁻⁹ m/s — correct.
- Mass extinctions: boundary ages match ICS (Ordovician 443.8, Devonian 358.9, P–Tr 251.9, T–J 201.4, K–Pg 66.0 Ma), Meishan U–Pb 251.941±0.037 Ma, Chicxulub 66.043±0.011 Ma, severities (~85% Ordovician genera, ~80–96% end-Permian species, ~50% end-Triassic genera) — correct.
- Geodesy: Earth radii (6371/6378/6357 km), geoid range ±100 m, Gal/mGal conversions, GNSS accuracy tiers, GOCE/GRACE descriptions — correct.
- Petroleum: TOC classes, Ro maturity windows, Archie equation, Young–Laplace/Pc_entry, seal capacity H_max = Pc/(Δρg) — correct.
- U-Pb zircon protocol: half-lives 4.468 Ga / 704 Ma, concordia approach, analytical uncertainties — correct.
- Geological time scale: ICS boundary ages (541, 485.4, 443.8, 419.2, 358.9, 298.9, 251.9, 201.4, 145, 66 Ma) match current ICS chart — correct.
- Disaster case studies: 1960 Valdivia Mw 9.5 / M₀ ≈ 2.7×10²² N·m; 2004 Sumatra Mw 9.1–9.3 / ~230k deaths; 2011 Tōhoku Mw 9.0–9.1 / M₀ ≈ 3.9×10²² / ~40 m run-up; 2015 Gorkha Mw 7.8; St. Helens VEI 5 / ~57 deaths / summit −400 m — all correct or properly hedged.
- Planetary geology (skim): Mercury/Venus/Mars/Moon radii, masses, densities, Caloris 1550 km, Olympus Mons 21.9 km, Valles Marineris 4000×7 km — correct.
- Himalaya (skim): convergence ~40 mm/yr, India underthrust >400 km, Everest 8849 m / K2 8611 m, 2015 Gorkha M7.8 — correct.
- Tsunami physics (aside from issue #9): c = √(gh) with worked examples (198 m/s @ 4000 m; 14 m/s @ 20 m), shoaling H ∝ h^(−1/4), L/h ≫ 1 justification, DART/PTWC/JMA facts — correct.
- Environmental geology: retardation R = 1 + (ρb/θ)Kd, AMD pyrite-oxidation chemistry, liner specs (K ≤ 1×10⁻⁷ cm/s) — correct.
- Water cycle: reservoir volumes (~1.335×10⁹ km³ ocean, ~13,000 km³ atmosphere, ~24×10⁶ km³ ice), fluxes (~505,000/458,000 km³ yr⁻¹), residence times, Richards equation — correct.

## Fixes applied (trivial only)

1. `01_FOUNDATIONS/laws_and_theories/physical_chemical_laws.md` L265 — LaTeX typo `\nrightarrow` → `\rightarrow` in the decay-law display equation.
2. `13_NATURAL_HAZARDS/tsunamis/tsunami_science.md` L22 — restored missing Japanese characters "(津波)" after "harbor wave".

No scientific content was rewritten; all substantive issues are flagged for review/correction by content owners.

## Items needing expert review (priority order)

1. **Glen-law depth-integrated velocity formula** (`glaciology_and_ice_sheets.md` §4.1) — dimensional inconsistency; verify against Paterson/Cuffey & Paterson form and fix coefficient/exponent.
2. **Tsunami energy ~10²³ J and "~10 gigatons TNT"** (`tsunami_science.md` §4.1) — verify against published estimates; likely should be ~10¹⁷–10¹⁸ J and a much larger TNT equivalence, or rephrase.
3. **Per-ppb radiative efficiencies for CH₄/N₂O** (`climate_science.md` §4.3) — check against Etminan/Myhre/IPCC AR6 radiative-efficiency tables; likely unit error.
4. **M_w dyne·cm conversion constant** (`seismology_and_seismic_waves.md` §5.3) — confirm intended form; should be ≈ −10.73.
5. **Diopside formula CaMgSiO₄** (`minerals_and_mineral_formation.md` L29) — change to CaMgSi₂O₆ (consistent with L144).
6. **Driving-stress worked example 0.78 → 0.078 MPa** (`glaciology_and_ice_sheets.md` §4.1).
7. **Stress-drop kbar parenthetical** (`seismology_and_seismic_waves.md` §5.5) — 0.1–1 kbar → 0.01–0.1 kbar.
8. **1960 Chile "total elastic energy ~10²² J"** (`seismology_and_seismic_waves.md` §2.4) — reconcile with the file's own energy–magnitude relation.
9. **Land carbon split 2000 GtC vegetation** (`climate_science.md` §7.1).
10. **St. Helens debris-avalanche volume 7.5 km³** (`disaster_case_studies.md`).
11. **Gulf Stream transport range 30–90 Sv** (`physical_oceanography.md` §5.5) — consider broadening to ~90–150 Sv.

## Overall assessment

The corpus is scientifically strong: governing equations are overwhelmingly correct and dimensionally consistent; SI units are used throughout with conversions noted; mineral formulas are essentially flawless (~25 spot-checks, one exception); geological ages match the current ICS chart; and event magnitudes/death tolls are accurate or properly hedged. Issues concentrate in **worked numerical examples** (Glacier Glen-law numbers, Rayleigh-number arithmetic, stress-drop conversion) and **one physically suspect energy figure** (tsunami 10²³ J). No systemic fabrication, unit confusion, or mass formula errors were found.
