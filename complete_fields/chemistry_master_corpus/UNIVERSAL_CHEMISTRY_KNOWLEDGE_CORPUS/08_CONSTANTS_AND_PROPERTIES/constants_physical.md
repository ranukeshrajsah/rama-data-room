---
title: "Constants Archive — Physical Properties of Reference Substances"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/08_CONSTANTS_AND_PROPERTIES/constants_physical.md
document_type: document
last_reviewed: 2026-11-24
---
# Constants Archive — Physical Properties of Reference Substances

- Archive: 08_CONSTANTS_AND_PROPERTIES
- File: `constants_physical.md`
- Record ID prefix: `PROP-` (continues numbering from `constants_atomic_molecular.md`, `constants_thermo_bond.md`)
- Agent: Y (constants + spectroscopy specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D001 (General Chemistry), D004 (Thermodynamics), D056 (Solution Thermodynamics), D021 (General Analytical Chemistry), D093 (Laboratory Safety)

---

## 1. Scope and conventions

Physical property data for reference substances used throughout the
corpus: melting point (mp), boiling point (bp), and density (ρ) of
common pure substances; detailed water-property tables; common solvent
properties. Temperatures are on **ITS-90** scale; pressures are standard
atmospheric (101.325 kPa) unless noted. Values are typical
literature/CRC values; entries marked `(unverified)` need confirmation
before precision use. Purity, polymorph, and measurement method cause
variations of ~0.1–1 °C in mp/bp and ~0.1–0.5% in density.

## 2. Reference substances — melting and boiling points (calibration standards)

| ID | Substance | mp (°C) | bp (°C) | Notes | Status | Source |
|---|---|---|---|---|---|---|
| PROP-000162 | Water | 0.00 | 100.00 | triple point 0.01 °C; bp at 101.325 kPa | established | ITS-90 defining point |
| PROP-000163 | Benzoic acid | 122.4 | 249.2 | common organic mp standard | established | CRC Handbook |
| PROP-000164 | Naphthalene | 80.3 | 218.0 | organic mp standard | established | CRC Handbook |
| PROP-000165 | Acetanilide | 113.3 | 304 (decomp) | organic mp standard | established | CRC Handbook |
| PROP-000166 | Indium | 156.6 | 2072 | metal DSC calibrant | established | NIST |
| PROP-000167 | Tin | 231.9 | 2602 | metal DSC calibrant | established | NIST |
| PROP-000168 | Zinc | 419.5 | 907 | metal DSC calibrant | established | NIST |
| PROP-000169 | Aluminum | 660.3 | 2519 | metal reference | established | NIST |
| PROP-000170 | Lead | 327.5 | 1749 | metal reference | established | NIST |
| PROP-000171 | Copper | 1084.6 | 2562 | metal reference | established | NIST |
| PROP-000172 | Iron | 1538 | 2862 | metal reference | established | NIST |
| PROP-000173 | Sodium chloride | 801 | 1413 | ionic reference | established | CRC Handbook |
| PROP-000174 | Sulfur | 115.2 | 444.6 | mp depends on allotrope (α-S ~115 °C) | established | CRC Handbook |

## 3. Water — detailed properties

### 3.1 Basic properties

| ID | Property | Value | Units | Conditions | Status | Source |
|---|---|---|---|---|---|---|
| PROP-000175 | Melting point | 0.00 | °C | 101.325 kPa | exact (ITS-90) | ITS-90 |
| PROP-000176 | Triple point | 0.01 | °C | 611.657 Pa | exact defining point | ITS-90 |
| PROP-000177 | Normal boiling point | 100.00 | °C | 101.325 kPa | exact | ITS-90 |
| PROP-000178 | Boiling point at 1 bar | ≈ 99.6 | °C | 100 kPa | established | steam tables |
| PROP-000179 | Density (max) | 999.972 | kg·m⁻³ | 3.98 °C | established | CRC Handbook |
| PROP-000180 | Density at 4 °C | 999.975 | kg·m⁻³ ≈ 1.000 g·cm⁻³ | 4 °C | established | CRC Handbook |
| PROP-000181 | Density at 25 °C | 997.05 | kg·m⁻³ | 25 °C, 1 atm | established | CRC Handbook |
| PROP-000182 | Specific heat capacity | 4.1813 (75.3 per mol) | kJ·kg⁻¹·K⁻¹ = J·mol⁻¹·K⁻¹ | 25 °C | established | CRC Handbook |
| PROP-000183 | Viscosity | 0.890 | mPa·s | 25 °C | established | CRC Handbook |
| PROP-000184 | Surface tension | 71.97 | mN·m⁻¹ | 25 °C | established | CRC Handbook |
| PROP-000185 | Thermal conductivity | 0.607 | W·m⁻¹·K⁻¹ | 25 °C | established | CRC Handbook |
| PROP-000186 | Vapor pressure | 3.169 | kPa | 25 °C | established | steam tables |
| PROP-000187 | Vapor pressure | 101.325 | kPa | 100 °C | exact (bp) | ITS-90 |
| PROP-000188 | Dielectric constant | 78.4 | — | 25 °C | established | CRC Handbook |
| PROP-000189 | pKw | 13.997 | — | 25 °C | established | see thermo_bond file |

### 3.2 Density of water vs temperature (saturated liquid, 1 atm)

| T (°C) | ρ (kg·m⁻³) | T (°C) | ρ (kg·m⁻³) |
|---|---|---|---|
| 0 | 999.84 | 40 | 992.22 |
| 3.98 (max) | 999.97 | 50 | 988.04 |
| 5 | 999.96 | 60 | 983.20 |
| 10 | 999.70 | 70 | 977.77 |
| 15 | 999.10 | 80 | 971.80 |
| 20 | 998.20 | 90 | 965.31 |
| 25 | 997.05 | 95 | 961.89 |
| 30 | 995.65 | 100 | 958.35 |

Note: density maximum at 3.98 °C is why ice floats; anomalous expansion
below 4 °C is critical for limnology and cryobiology.

### 3.3 Vapor pressure of water vs temperature (kPa)

| T (°C) | p (kPa) | T (°C) | p (kPa) |
|---|---|---|---|
| 0 | 0.611 | 50 | 12.34 |
| 10 | 1.228 | 60 | 19.95 |
| 20 | 2.339 | 70 | 31.19 |
| 25 | 3.169 | 80 | 47.39 |
| 30 | 4.246 | 90 | 70.11 |
| 40 | 7.385 | 100 | 101.325 |

## 4. Common solvents — physical properties (20 °C unless noted)

> Values are for pure solvents at 20 °C, 1 atm. Density in g·cm⁻³.
> Boiling points at 101.325 kPa. Azeotropes and mixtures not covered.

| ID | Solvent | mp (°C) | bp (°C) | ρ (g·cm⁻³) | Status | Notes |
|---|---|---|---|---|---|---|
| PROP-000190 | Methanol | −97.7 | 64.7 | 0.7918 | established | highly polar, protic |
| PROP-000191 | Ethanol | −114.1 | 78.4 | 0.7893 | established | protic, miscible with water |
| PROP-000192 | 1-Propanol | −127.0 | 97.2 | 0.8034 | established | protic |
| PROP-000193 | Isopropanol | −89.5 | 82.3 | 0.7851 | established | protic |
| PROP-000194 | Acetone | −95.0 (−94.7) | 56.1 | 0.7845 | established | aprotic dipolar |
| PROP-000195 | Acetonitrile | −45.0 | 81.6 | 0.7867 | established | aprotic dipolar, toxic |
| PROP-000196 | Acetic acid | 16.6 | 118.1 | 1.0498 | established | protic, corrosive |
| PROP-000197 | Formic acid | 8.4 | 100.7 | 1.2201 | established | protic, corrosive |
| PROP-000198 | Dichloromethane (DCM) | −95.0 | 39.6 | 1.3266 | established | chlorinated, suspected carcinogen |
| PROP-000199 | Chloroform | −63.5 | 61.2 | 1.4832 | established | chlorinated, probable carcinogen |
| PROP-000200 | Carbon tetrachloride | −22.9 | 76.7 | 1.5940 | established | chlorinated, toxic |
| PROP-000201 | 1,2-Dichloroethane | −35.3 | 83.5 | 1.2532 | established | chlorinated, toxic |
| PROP-000202 | Toluene | −94.9 | 110.6 | 0.8669 | established | aromatic, flammable |
| PROP-000203 | Benzene | 5.5 | 80.1 | 0.8765 | established | carcinogen — avoid routine use |
| PROP-000204 | Xylene (mixed isomers) | ~−47 to −25 | ~138–144 | ~0.86–0.87 | established (isomer-dependent) | flammable |
| PROP-000205 | n-Hexane | −95.3 | 68.7 | 0.6594 | established | neurotoxic (chronic) |
| PROP-000206 | n-Pentane | −129.8 | 36.1 | 0.6262 | established | flammable |
| PROP-000207 | Cyclohexane | 6.5 | 80.7 | 0.7739 | established | flammable |
| PROP-000208 | Diethyl ether | −116.2 | 34.6 | 0.7134 | established | extremely flammable, peroxide risk |
| PROP-000209 | Tetrahydrofuran (THF) | −108.4 | 66.0 | 0.8892 | established | peroxide risk on storage |
| PROP-000210 | 1,4-Dioxane | 11.8 | 101.1 | 1.0336 | established | probable carcinogen, miscible with water |
| PROP-000211 | Ethyl acetate | −84.0 | 77.1 | 0.9020 | established | ester, flammable |
| PROP-000212 | Butyl acetate | −77.4 | 126.1 | 0.8826 | established | ester |
| PROP-000213 | Dimethylformamide (DMF) | −61.0 | 153 | 0.9445 | established | polar aprotic, reproductive toxicant |
| PROP-000214 | Dimethyl sulfoxide (DMSO) | 18.5 | 189 | 1.0955 | established | polar aprotic, penetrates skin |
| PROP-000215 | Dimethylacetamide (DMAc) | −20 | 165 | 0.9374 | established (approx) | polar aprotic, toxic |
| PROP-000216 | N-Methyl-2-pyrrolidone (NMP) | −24 | 202 | 1.028 | established (approx) | polar aprotic, reproductive toxicant |
| PROP-000217 | Pyridine | −41.6 | 115.2 | 0.9831 | established | toxic, foul odor |
| PROP-000218 | Triethylamine | −114.7 | 89.5 | 0.726 | established | flammable, fishy odor |
| PROP-000219 | Aniline | −6.3 | 184.1 | 1.0217 | established | toxic, absorbed through skin |
| PROP-000220 | Nitromethane | −28.5 | 101.3 | 1.1371 | established | explosive hazard, toxic |
| PROP-000221 | Ethylene glycol | −12.9 | 197.3 | 1.1132 | established | toxic if ingested |
| PROP-000222 | Glycerol | 17.8 | 290 (decomp) | 1.2613 | established | viscous, nonvolatile |
| PROP-000223 | 2-Methoxyethanol | −85.6 | 124.5 | 0.9647 | established | teratogen — avoid |
| PROP-000224 | Sulfuric acid (98%) | ~10 | ~337 (decomp) | 1.8361 | established | corrosive, hygroscopic |
| PROP-000225 | Phosphoric acid (85%) | ~21 | ~158 | 1.685 | established (approx) | corrosive |
| PROP-000226 | Hydrochloric acid (37%) | −27 | ~110 (azeotrope) | 1.19 | established | corrosive, fuming |
| PROP-000227 | Nitric acid (70%) | −42 | 83 (azeotrope) | 1.4134 | established | strong oxidizer, corrosive |
| PROP-000228 | Ammonia (liquid) | −77.7 | −33.3 | 0.682 (at bp) | established | toxic gas, pressurized |
| PROP-000229 | Hydrazine (hydrazine hydrate) | ~2 | 114 | ~1.03 | established (approx) | toxic, carcinogen |

## 5. Additional reference data

### 5.1 Common reference liquids for density/specific-gravity work

| Substance | ρ at 20 °C (g·cm⁻³) | Notes |
|---|---|---|
| Water | 0.99820 | see §3 |
| Cyclohexane | 0.7739 | density standard |
| Toluene | 0.8669 | density standard |
| Chloroform | 1.4832 | density standard |
| Carbon tetrachloride | 1.5940 | density standard |
| Mercury | 13.534 | liquid metal, toxic |

### 5.2 Melting-point depressants / cryogenic fluids (reference)

| Substance | mp (°C) | Notes |
|---|---|---|
| Dry ice (solid CO₂) | −78.5 (sublimes) | cooling bath |
| Liquid nitrogen | −210.0 | cryogen |
| Liquid argon | −189.3 | cryogen |
| Liquid helium | −269.7 (at 1 atm) | cryogen |
| Acetone/dry-ice bath | ~−78 | common lab cooling |
| Ethanol/dry-ice bath | ~−116 | common lab cooling |
| Isopropanol/dry-ice bath | ~−78 to −90 | common lab cooling |
| Methanol/liquid-N₂ bath | ~−98 | common lab cooling |

## 6. Notes and caveats

- Boiling points depend on atmospheric pressure; for precise work use
  the Antoine equation or NIST WebBook with stated pressure.
- Density values at 20 °C are standard; temperature coefficient is
  ~0.1–0.2%/°C for most organic solvents (water is anomalous near 4 °C).
- For azeotropic mixtures (e.g., ethanol–water 95.6% bp 78.2 °C), see
  `constants_thermo_bond.md` or specialized tables.
- Safety: several common solvents are flammable, toxic, or
  carcinogenic; see D093 (Laboratory Safety) and 15_SAFETY_AND_TOXICOLOGY
  before routine use.
- Values compiled from CRC Handbook of Chemistry and Physics and NIST
  WebBook; last-digit agreement between sources is not guaranteed.
