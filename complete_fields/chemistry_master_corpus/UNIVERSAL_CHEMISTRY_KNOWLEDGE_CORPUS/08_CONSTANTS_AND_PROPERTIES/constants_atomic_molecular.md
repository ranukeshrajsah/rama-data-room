---
title: "Constants Archive — Fundamental and Atomic/Molecular Constants"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/08_CONSTANTS_AND_PROPERTIES/constants_atomic_molecular.md
document_type: document
last_reviewed: 2026-11-24
---
# Constants Archive — Fundamental and Atomic/Molecular Constants

- Archive: 08_CONSTANTS_AND_PROPERTIES
- File: `constants_atomic_molecular.md`
- Record ID prefix: `PROP-` (property/constant records; seeds PROP-000001..000011 reserved for generic property types in `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes.tsv`)
- Agent: Y (constants + spectroscopy specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D001 (General Chemistry), D002 (Physical Chemistry), D007 (Quantum Chemistry), D046 (Computational Chemistry)

---

## 1. Scope

This file records the fundamental physical constants used throughout the
corpus, plus atomic/molecular-scale constants (particle masses, Bohr
radius, Rydberg constant, fine-structure constant, derived electrostatic
and magnetic constants). Values follow CODATA 2018/2022; since the 2019
SI revision several constants are **exact** by definition.

## 2. Record format

Each record lists: quantity, symbol, value, units, conditions,
status (exact / experimental / theoretical / derived), uncertainty,
source. Uncertain values are marked `(unverified)`.

## 3. Defining (exact) constants — SI 2019+

| ID | Quantity | Symbol | Value | Units | Conditions | Status | Uncertainty | Source |
|---|---|---|---|---|---|---|---|---|
| PROP-000012 | Planck constant | h | 6.62607015 × 10⁻³⁴ | J·s | exact by definition | exact | 0 | CODATA 2019 SI revision |
| PROP-000013 | Speed of light in vacuum | c | 299 792 458 | m·s⁻¹ | exact by definition | exact | 0 | CODATA 2019 SI revision |
| PROP-000014 | Elementary charge | e | 1.602 176 634 × 10⁻¹⁹ | C | exact by definition | exact | 0 | CODATA 2019 SI revision |
| PROP-000015 | Boltzmann constant | kB | 1.380 649 × 10⁻²³ | J·K⁻¹ | exact by definition | exact | 0 | CODATA 2019 SI revision |
| PROP-000016 | Avogadro constant | NA | 6.022 140 76 × 10²³ | mol⁻¹ | exact by definition | exact | 0 | CODATA 2019 SI revision |

## 4. Derived constants — exact by combination of defining constants

| ID | Quantity | Symbol | Value | Units | Conditions | Status | Uncertainty | Source |
|---|---|---|---|---|---|---|---|---|
| PROP-000017 | Molar gas constant | R = NA·kB | 8.314 462 618 153 24 | J·mol⁻¹·K⁻¹ | exact; also = Pa·m³·mol⁻¹·K⁻¹ | derived (exact) | 0 | CODATA 2019; NIST |
| PROP-000018 | Faraday constant | F = NA·e | 96 485.332 123 310 … | C·mol⁻¹ | exact (post-2019) | derived (exact) | 0 | CODATA 2019; NIST |
| PROP-000019 | Electron-volt in joules | eV = e×1 V | 1.602 176 634 × 10⁻¹⁹ | J | exact | derived (exact) | 0 | CODATA 2019 |
| PROP-000020 | Reduced Planck constant | ħ = h/2π | 1.054 571 817 … × 10⁻³⁴ | J·s | exact; = 1.054571817…e-34 | derived (exact) | 0 | CODATA 2019 |
| PROP-000021 | wavenumber–energy factor | hc | 1.986 445 86 … × 10⁻²⁵ | J·m | exact product | derived (exact) | 0 | CODATA 2019 |
| PROP-000022 | Boltzmann constant in eV/K | kB/e | 8.617 333 262 145 … × 10⁻⁵ | eV·K⁻¹ | exact | derived (exact) | 0 | CODATA 2019 |
| PROP-000023 | First radiation constant (spectral radiance per unit wavelength) | c1L = 2hc² | 1.191 042 972 … × 10⁻¹⁶ | W·m²·sr⁻¹ | exact | derived (exact) | 0 | CODATA 2019 |
| PROP-000024 | Second radiation constant | c2 = hc/kB | 1.438 776 877 … × 10⁻² | m·K | exact | derived (exact) | 0 | CODATA 2019 |

## 5. Particle and atomic constants (CODATA experimental values)

| ID | Quantity | Symbol | Value | Units | Conditions | Status | Uncertainty | Source |
|---|---|---|---|---|---|---|---|---|
| PROP-000025 | Electron mass | me | 9.109 383 701 5(28) × 10⁻³¹ | kg | free electron | experimental | 3.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000026 | Proton mass | mp | 1.672 621 923 69(51) × 10⁻²⁷ | kg | free proton | experimental | 3.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000027 | Neutron mass | mn | 1.674 927 498 04(95) × 10⁻²⁷ | kg | free neutron | experimental | 5.7 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000028 | Atomic mass constant | u (= 1/12 m(¹²C)) | 1.660 539 066 60(50) × 10⁻²⁷ | kg | = 931.494 102 42(28) MeV/c² | experimental | 3.0 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000029 | Molar mass constant | Mu = NA·u | ≈ 1.000 000 0 … g·mol⁻¹ | g·mol⁻¹ | ≈ 0.99999999965(30) g·mol⁻¹ (CODATA 2018); exact value depends on u | derived | ~3 × 10⁻¹⁰ rel | CODATA 2018 (unverified digits) |
| PROP-000030 | Electron rest energy | me·c² | 8.187 105 776 9(29) × 10⁻¹⁴ | J = 0.510 998 950 00(15) MeV | free electron | experimental | 3.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000031 | Proton rest energy | mp·c² | 1.503 277 593 98(46) × 10⁻¹⁰ | J = 938.272 088 16(29) MeV | free proton | experimental | 3.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000032 | Bohr magneton | μB = eħ/2me | 9.274 010 078 3(28) × 10⁻²⁴ | J·T⁻¹ = 5.788 381 8060(17) × 10⁻⁵ eV·T⁻¹ | free electron | experimental | 3.0 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000033 | Nuclear magneton | μN = eħ/2mp | 5.050 783 746 1(15) × 10⁻²⁷ | J·T⁻¹ = 3.152 451 258 53(46) × 10⁻⁸ eV·T⁻¹ | free proton | experimental | 3.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000034 | Electron g-factor | ge | 2.002 319 304 362 56(35) | — | free electron (QED) | experimental | 1.7 × 10⁻¹³ rel | CODATA 2018 |
| PROP-000035 | Proton g-factor | gp | 5.585 694 689 3(16) | — | free proton | experimental | 2.9 × 10⁻¹⁰ rel | CODATA 2018 |

## 6. Atomic-structure and spectroscopic constants

| ID | Quantity | Symbol | Value | Units | Conditions | Status | Uncertainty | Source |
|---|---|---|---|---|---|---|---|---|
| PROP-000036 | Bohr radius | a0 = 4πε₀ħ²/me·e² | 5.291 772 109 03(80) × 10⁻¹¹ | m | ground state of H | experimental | 1.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000037 | Rydberg constant (infinite mass) | R∞ | 10 973 731.568 160(21) | m⁻¹ | = 109 737.315 68 cm⁻¹ | experimental | 1.9 × 10⁻¹² rel | CODATA 2018 |
| PROP-000038 | Rydberg constant (hydrogen) | RH = R∞/(1+me/mp) | 10 967 758.340 … | m⁻¹ | 109 677.58 cm⁻¹ (unverified last digits) | derived | ~2 × 10⁻¹² rel | CODATA 2018 (approx digits) |
| PROP-000039 | Rydberg energy | Ry∞·hc = me·e⁴/(8ε₀²h³c) | 2.179 872 361 103 5(13) × 10⁻¹⁸ J = 13.605 693 122 994(23) eV | J / eV | infinite nuclear mass | experimental | 6.1 × 10⁻¹¹ rel | CODATA 2018 |
| PROP-000040 | Fine-structure constant | α = e²/(4πε₀ħc) | 7.297 352 569 3(11) × 10⁻³ | — | dimensionless | experimental | 1.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000041 | Inverse fine-structure constant | 1/α | 137.035 999 084 … | — | ≈ 137.036 | derived | ~1.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000042 | Hartree energy | Eh = 2Ry∞·hc | 4.359 744 722 207 1(85) × 10⁻¹⁸ J = 27.211 386 245 988(53) eV | J / eV | atomic unit of energy | experimental | 2.0 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000043 | Classical electron radius | re = e²/(4πε₀mec²) | 2.817 940 326 2(13) × 10⁻¹⁵ | m | | experimental | 4.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000044 | Thomson scattering cross-section | σT = (8π/3)re² | 6.652 458 732 1(60) × 10⁻²⁹ | m² | low-energy photon–electron scattering | derived | 9.0 × 10⁻¹¹ rel | CODATA 2018 |
| PROP-000045 | Permittivity of vacuum | ε₀ | 8.854 187 812 8(13) × 10⁻¹² | F·m⁻¹ | post-2019: measured, not exact | experimental | 1.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000046 | Permeability of vacuum | μ₀ | 1.256 637 062 12(19) × 10⁻⁶ | N·A⁻² | post-2019: measured ≈ 4π×10⁻⁷ within 2×10⁻¹⁰ | experimental | 1.5 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000047 | Vacuum impedance | Z₀ = √(μ₀/ε₀) | 376.730 313 668 … Ω | Ω | ≈ 376.73 | derived | ~1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000048 | Gyromagnetic ratio (¹H) | γ(¹H) | 2.675 221 874 4(11) × 10⁸ | rad·s⁻¹·T⁻¹ | NMR | experimental | 4.1 × 10⁻¹⁰ rel | CODATA 2018 |
| PROP-000049 | Gyromagnetic ratio (¹³C) | γ(¹³C) | 6.728 284 16(18) × 10⁷ | rad·s⁻¹·T⁻¹ | NMR | experimental | 2.7 × 10⁻⁹ rel | CODATA 2018 |
| PROP-000050 | Larmor frequency constant (¹H) | γ(¹H)/2π | 42.577 478 518 … MHz·T⁻¹ | MHz·T⁻¹ | NMR | derived | ~4 × 10⁻¹⁰ rel | CODATA 2018 |

## 7. Notes

- "Exact" values are definitional in the 2019 SI; they carry zero
  uncertainty. Values marked experimental carry CODATA standard
  uncertainties; last digits shown may be rounded.
- CODATA 2022 adjustments changed some central values at the
  ~10⁻¹⁰–10⁻¹² relative level for a few entries (e.g., α, a₀, R∞); the
  displayed digits remain valid to the stated precision. Consult
  physics.nist.gov/cuu/Constants for the latest adjustment before
  precision work.
- The molar mass constant M_u is ≈ 1 g·mol⁻¹ but is *not* exactly 1;
  conventional atomic masses are referenced to M(¹²C) = 12 g·mol⁻¹ by
  IUPAC definition (see `constants_physical.md` §atomic masses note).
- Avogadro constant NA = 6.022 140 76 × 10²³ mol⁻¹ is exact; it fixes
  the mole. Molar gas constant R = NA·kB is likewise exact.
