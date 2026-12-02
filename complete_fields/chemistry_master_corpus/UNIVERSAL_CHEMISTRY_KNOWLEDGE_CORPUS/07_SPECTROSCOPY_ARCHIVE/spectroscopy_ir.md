---
title: "Spectroscopy Archive — Infrared (IR) Spectroscopy"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_ir.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — Infrared (IR) Spectroscopy

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_ir.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: Y (constants + spectroscopy specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D087 (NMR), D088 (IR/Raman/UV-Vis), D021 (General Analytical Chemistry), D090 (Microscopy/Surface Analysis)

---

## 1. Scope and scientific principle

Infrared (IR) spectroscopy measures the absorption of infrared radiation by
molecular vibrations. A molecule absorbs IR radiation only when two conditions
are met simultaneously (selection rule):

1. The photon energy matches (approximately) a vibrational transition of the
   molecule: `ΔE = hν`, with `ν` in the range ~50–4000 cm⁻¹ for mid-IR.
2. The vibration produces a change in the molecular dipole moment
   (∂μ/∂Q ≠ 0). Symmetric vibrations of homonuclear diatomics (e.g., O₂, N₂,
   the C=C stretch of ethylene in isolation) are IR-inactive but may be
   Raman-active (mutual exclusion rule for centrosymmetric molecules).

For a harmonic oscillator, vibrational frequency

```
ν̃ = (1/2πc)·sqrt(k/μ)   [cm⁻¹]
```

where `k` is the force constant (bond stiffness) and `μ` the reduced mass.
Heavier atoms → lower wavenumber; stronger (shorter, higher-order) bonds →
higher wavenumber. The `ν̃ = 1/λ = ν/c` wavenumber scale is the conventional
abscissa for IR spectra.

For a polyatomic molecule with `N` atoms there are `3N − 6` (non-linear) or
`3N − 5` (linear) normal modes; overtones (Δv = 2), combination bands, and
Fermi resonances add weaker features.

## 2. Physical interaction

- Photon energies: mid-IR ≈ 0.006–0.16 eV (400–4000 cm⁻¹); near-IR
  4000–12,500 cm⁻¹; far-IR <400 cm⁻¹ (lattice vibrations, heavy-atom bends).
- Interaction strength: dipole–field coupling; absorption coefficient
  typically 10–10⁴ L mol⁻¹ cm⁻¹ for fundamentals.
- No ionization, no fragmentation: IR is a non-destructive, non-ionizing
  probe (unlike MS).

## 3. Instrumentation

Typical mid-IR Fourier-transform (FT-IR) spectrometer components:

| Component | Function | Notes |
|---|---|---|
| Source | Globar (SiC) heated to ~1200–1400 °C; Nernst glower (rare earth oxides) | continuous mid-IR continuum |
| Beam splitter | Ge/KBr or mylar/Si thin film | 50/50 amplitude splitter |
| Interferometer | Michelson with moving mirror | optical path difference Δ = 2·v·t; HeNe reference laser |
| Detector | DTGS (pyroelectric, room T), MCT (HgCdTe, liquid-N₂ cooled, high D*), InSb | cooled detectors give best S/N |
| Sampling optics | transmission cells, ATR (ZnSe/Ge diamond), DRIFTS, gas cells | see §5 |
| Software | Fourier transform, phase correction, baseline correction, library search | Happ–Genzel or similar phase correction |

FT advantage: multiplex (Felgett) + throughput (Jacquinot) gains; a full
spectrum is acquired in ~1 s; resolution selectable (0.5–8 cm⁻¹ typical).
Dispersive grating instruments survive only in low-cost/portable units.

## 4. Sample preparation

| State | Method | Notes |
|---|---|---|
| Solid (KBr pellet) | ~1–2 mg sample + ~200 mg dry KBr, pressed at ~10 t | hygroscopic — dry KBr; pellets transparent to ~400 cm⁻¹ |
| Solid (Nujol/mull) | mineral-oil mull between NaCl plates | Nujol C–H bands at ~2900, 1460, 1370 cm⁻¹ overlap sample bands — use Fluorolub or hexachlorobutadiene instead when needed |
| Solution | NaCl/KBr plates (aqueous/organic), CaF₂ (aqueous, to ~1000 cm⁻¹), path 0.01–1 mm | solvent bands must be subtracted or avoided |
| Gas | 5–20 cm path cells, NaCl/KBr/Si windows | rotational fine structure resolved at high resolution |
| ATR | diamond/ZnSe/Ge crystal, single bounce to multi-bounce | minimal prep; penetration depth ~1–5 µm, wavelength dependent (deeper at long λ) — effective path varies with ν̃; quantitative use needs care |
| DRIFTS | diffuse-reflectance, dilute in KBr | for powders |

Common pitfalls: KBr pellets and mulls are hygroscopic (broad O–H at
~3400 cm⁻¹ and H–O–H bend ~1640 cm⁻¹); NaCl windows unusable below ~600 cm⁻¹;
ATR spectra are not directly comparable to transmission quantitatively.

## 5. Measurement

- Single-beam or (FT) double-beam ratio I(ν̃)/I₀(ν̃); %T or absorbance A.
- Resolution: 2 cm⁻¹ adequate for routine organic ID; 0.5 cm⁻¹ or better for
  gas-phase rotational structure; pressure-broadened gas lines need ≤0.5 cm⁻¹.
- Scans: co-add 8–64 scans; noise ∝ 1/√N.
- Range: 4000–400 cm⁻¹ routine; extend to 50–700 cm⁻¹ (far-IR) for
  inorganics/organometallics.

## 6. Data representation

- Plot % transmittance vs. wavenumber (cm⁻¹), or absorbance.
- Baseline slopes arise from scattering (KBr pellets), ATR artifacts, or
  detector nonlinearity; correct before quantitative use.
- Spectral libraries (e.g., NIST WebBook, Sadtler) match by correlation
  coefficient; mixture spectra do NOT match single-component libraries.

## 7. Peak interpretation — characteristic regions (mid-IR)

Values below are standard literature ranges for neat/solution-phase organic
compounds at ambient conditions; treat as guides, not absolute positions
(hydrogen bonding shifts O–H/N–H by up to several hundred cm⁻¹; conjugation
lowers C=O by 10–40 cm⁻¹; ring strain raises frequencies).

### X–H stretching region, 4000–2500 cm⁻¹

| Group | Range (cm⁻¹) | Intensity / shape | Notes |
|---|---|---|---|
| O–H (free, alcohol/phenol) | ~3600–3550 | medium, sharp | dilute solution, non-H-bonding solvent |
| O–H (H-bonded) | ~3400–3200 | strong, broad | neat/liquid, H-bonded solids |
| O–H (carboxylic acid, H-bonded dimer) | ~3300–2500 | very broad | overlaps C–H region |
| N–H (1° amine) | ~3500–3350 | two bands | symmetric + antisymmetric |
| N–H (2° amine) | ~3350–3310 | one band | |
| N–H (amide) | ~3350–3180 | medium | 1° amide; 2° amide ~3300–3100 |
| ≡C–H (terminal alkyne) | ~3330–3260 | strong, sharp | ≡C–H stretch |
| =C–H (alkene/aromatic/vinyl) | ~3100–3000 | weak–medium | often buried under C–H |
| C–H (sp³) | ~2960–2850 | strong | CH₃ ~2960, 2870; CH₂ ~2926, 2853; CH ~2890 |
| O–H/N–H overtone/combination | ~2000–1650 | weak | |
| O–H bend (water/alcohol) | ~1640–1630 | medium | scissoring |

### Triple-bond region, 2500–2000 cm⁻¹

| Group | Range (cm⁻¹) | Notes |
|---|---|---|
| C≡C (terminal, ≡C–H) | ~2140–2100 | medium–weak |
| C≡C (internal/symmetric) | ~2260–2190 (can be weak/absent) | |
| C≡N (nitrile) | ~2260–2220 | strong, sharp |
| C≡O (metal carbonyl) | ~2140–1850 | organometallics |
| N₃ (azide) | ~2200–2100 | asymmetric stretch, very strong |
| N≡N | ~2350 | |
| CO₂ | ~2350 (asym.), ~667 (bend) | gas-phase doublet ~2349 |

### Double-bond region, 2000–1500 cm⁻¹

| Group | Range (cm⁻¹) | Notes |
|---|---|---|
| C=O (general) | ~1850–1650 | the strongest, most diagnostic band |
| — anhydride | ~1850 & ~1780 (two bands) | cyclic anhydrides ~1850/1760 |
| — acyl chloride | ~1810–1780 | |
| — ester (saturated) | ~1750–1735 | conjugated ester ~1730–1715 |
| — aldehyde | ~1740–1715 | conjugated aldehyde ~1715–1685 |
| — ketone (saturated) | ~1725–1705 | cyclopentanone ~1745 (ring strain); α,β-unsat. ~1690–1660 |
| — carboxylic acid (dimer) | ~1725–1700 | |
| — amide I (C=O) | ~1690–1630 | H-bonded 1°/2° amides ~1650 |
| — carbonate | ~1740–1690 | |
| C=C | ~1680–1620 | intensity depends on symmetry; conjugation lowers |
| C=N (imine/oxime) | ~1690–1640 | |
| N–H bend (1° amine) | ~1650–1580 | scissoring |
| conjugated C=O/C=C ring modes | ~1600–1500 | aromatic ring modes also here |
| NO₂ asym. / sym. | ~1560–1500 / ~1380–1340 | nitro group diagnostic pair |

### Fingerprint region, 1500–400 cm⁻¹

| Group | Range (cm⁻¹) | Notes |
|---|---|---|
| CH₃ asym./sym. bend | ~1470–1430 / ~1385–1360 | |
| CH₂ scissor | ~1470–1445 | |
| C–O stretch (alcohol, ether, ester, acid) | ~1300–1000 | broad range; C–O position is diagnostic of functional class |
| C–F | ~1400–1000 | strong |
| Si–O–Si / Si–O | ~1130–1000 | very strong in siloxanes |
| S=O (sulfone/sulfoxide) | ~1330–1120 (sulfone pair ~1325/1145) | sulfoxide ~1050 |
| P=O | ~1300–1200 | strong |
| P–O–C | ~1050–970 | |
| C–Cl | ~800–600 | |
| C–Br | ~650–500 | |
| C–I | ~600–400 | |
| out-of-plane C–H (aromatic/alkene) | ~1000–650 | substitution-pattern diagnostic |
| skeletal vibrations, lattice modes | <600 | often too complex for routine ID; far-IR useful for inorganics |

## 8. Calibration and quantification

- Wavenumber calibration: polystyrene film (NIST SRM 1921) or gas-phase
  reference lines (e.g., H₂O vapor, CO₂) to ≤0.1 cm⁻¹ accuracy; routine
  FT-IR calibrated to ±0.5 cm⁻¹ against HeNe laser reference.
- Intensity calibration (transmission → absorbance): Beer–Lambert law
  `A = ε·c·l` applies to isolated bands; overlapping bands require
  deconvolution or multivariate calibration (PLS).
- Quantitative IR is possible but less sensitive than UV-Vis; ATR and
  transmission geometries give different effective pathlengths.
- Library searching: correlation over 4000–1800 cm⁻¹ (functional-group
  region) is standard; include fingerprint cautiously (solvent/physical
  state dependent).

## 9. Resolution and sensitivity

- Spectral resolution: FT-IR easily achieves 0.25–4 cm⁻¹; typical organic
  ID uses 2–4 cm⁻¹. Resolution element vs. line width: gas-phase lines can
  be <0.1 cm⁻¹ (Doppler/pressure limited).
- Sensitivity: routine detection ~µg–mg for transmission; µg for ATR with
  MCT detector; gas-phase trace analysis (ppb) possible with long-path cells.
- Signal-to-noise improves as √N_scans; typical S/N > 500:1 achievable.

## 10. Limitations

- IR-inactive modes (homonuclear bonds, symmetric vibrations of centrosymmetric
  molecules) invisible → Raman or other technique needed.
- Strongly absorbing solvents (water, alcohols) mask large spectral regions;
  use ATR with short effective path or D₂O.
- Quantitation hindered by scattering, ATR penetration-depth dependence on
  wavelength, and band overlap.
- Thin films and KBr windows limited to >~400 cm⁻¹ (some to 200 cm⁻¹ with
  polyethylene windows); far-IR needs special optics/detectors.
- Cannot determine complete structure — functional-group identification,
  not molecular formula or connectivity alone.
- Water vapor and CO₂ (2350 cm⁻¹) atmospheric interference unless purged
  with dry N₂ or the instrument is sealed.

## 11. Artifacts and pitfalls

- Atmospheric H₂O/CO₂ bands — purge or subtract.
- KBr pellet moisture; NaCl hygroscopicity below ~600 cm⁻¹ (use CsI).
- ATR: penetration depth varies ~λ (deeper penetration at low ν̃), distorting
  relative band intensities vs. transmission; contact pressure affects
  spectra.
- Emission artifacts when measuring hot samples (source self-emission).
- Interferogram phase errors → derivative-shaped bands (bad phase
  correction); check zero-path difference alignment.
- Saturation: bands exceeding ~1.5–2 AU lose linearity — dilute or thin.
- Over-interpretation of library hits on impure samples; mixture spectra
  match poorly.

## 12. Applications

- Functional-group identification and compound ID (pharma QC, forensic,
  polymer QC).
- Reaction monitoring (in situ ATR-IR for kinetics, catalysis).
- Polymer analysis: crystallinity, crosslinking, degradation, copolymer
  composition.
- Environmental: identification of unknowns, oil spill "fingerprinting".
- Biomedical: tissue imaging (IR microspectroscopy), protein secondary
  structure (amide I/II deconvolution).
- Process control: online FT-IR for gas monitoring, fermentation.
- Forensic: paint, fiber, explosive residue screening.

## 13. Reference spectra records (SPEC- ids)

Values are standard literature positions (ambient, neat/solution unless noted);
not fabricated. Sources cited per entry.

### SPEC-000001 — Water, liquid, mid-IR
- Technique: IR (transmission or ATR)
- Bands (cm⁻¹): O–H stretch ~3400 (very broad); O–H bend ~1640 (medium);
  libration/bend combination <800 weak.
- Status: well-established. Source: NIST WebBook; standard texts (Skoog,
  Holler & Crouch; Silverstein).

### SPEC-000002 — Acetone (propanone), neat liquid, mid-IR
- Bands (cm⁻¹): O=CH? — corrected key bands: C=O ~1715 (strong); CH₃
  symmetric/asymmetric stretches ~2960/2870; CH₃ bends ~1420, 1360;
  C–C–C skeletal ~1220, 1090.
- Status: well-established. Source: NIST WebBook IR spectrum of acetone;
  PNNL condensed-phase library.

### SPEC-000003 — Benzene, neat liquid, mid-IR
- Bands (cm⁻¹): aromatic C–H stretches ~3060–3030; ring C=C modes
  ~1600, 1480, 1450; C–H out-of-plane bends ~1030, 1010, 670.
- Status: well-established. Source: NIST WebBook; Silverstein et al.

### SPEC-000004 — Polystyrene thin film, mid-IR (wavenumber standard)
- Bands (cm⁻¹): aromatic C–H ~3060; C–H stretches 2924, 2850; ring modes
  ~1944, 1871, 1802 (combination region, sharp); C–H bends 1493, 1452;
  C–H out-of-plane 1028, 906, 755, 698, 540.
- Status: well-established calibration standard. Source: NIST/ASTM E1421;
  common FT-IR calibration film.

### SPEC-000005 — Carbon dioxide gas, mid-IR (atmospheric reference)
- Bands (cm⁻¹): asymmetric stretch ~2349 (P/R branches); bending mode ~667
  (gas), ~600–640 broadened in condensed phases.
- Status: well-established. Source: HITRAN; NIST WebBook.

### SPEC-000006 — Sodium chloride, solid (far-IR / lattice)
- Bands (cm⁻¹): TO phonon modes ~164 cm⁻¹ (TO), ~268 cm⁻¹ (LO) region;
  Reststrahlen band ~200–350 cm⁻¹ opaque.
- Status: well-established (lattice dynamics). Source: standard solid-state
  texts; values approximate — marked where needed.

### SPEC-000007 — Poly(methyl methacrylate) (PMMA), film, mid-IR
- Bands (cm⁻¹): C=O ester ~1730; C–O stretches ~1270, 1145; CH₃ bends
  ~1480, 1380; C–H stretches ~3000, 2950, 2850.
- Status: well-established. Source: standard polymer IR references.

### SPEC-000008 — Ammonia gas, mid-IR (ν₂/ν₄ region)
- Bands (cm⁻¹): ν₁ symmetric stretch ~3337; ν₂ umbrella bend ~950
  (inversion doubling); ν₃ asymmetric stretch ~3444; ν₄ bend ~1627.
- Status: well-established gas-phase values. Source: NIST WebBook; HITRAN.

## 14. Cross-technique notes

- IR vs Raman: complementary selection rules; Raman preferred for aqueous
  samples and symmetric bonds (C=C, C≡N, S–S). See `spectroscopy_raman_epr_other.md`.
- IR imaging (FT-IR microspectroscopy): diffraction-limited spatial
  resolution ~3–10 µm; focal-plane-array detectors for hyperspectral maps.
- 2D-IR spectroscopy (ultrafast) probes vibrational coupling and dynamics —
  see D055 (Photophysics and Ultrafast Science).
- Near-IR (4000–12,500 cm⁻¹) used for overtone quantification in pharma and
  food (water, fat assay); not covered in detail here.

## 15. Major equations and glossary

Equations: `ν̃ = ν/c = 1/λ`; `ν̃ = (1/2πc)√(k/μ)`; Beer–Lambert `A = εcl`;
`A = −log10(T)` with `T = I/I₀`.

Glossary: wavenumber (cm⁻¹), %T, absorbance, ATR, DRIFTS, interferogram,
phase correction, apodization, Reststrahlen band, Fermi resonance, KBr pellet,
mull, fingerprint region, functional-group region.

## 16. Bibliography (core sources)

- Silverstein, R. M.; Webster, F. X.; Kimler, D. J. *Spectrometric
  Identification of Organic Compounds*, 7th ed., Wiley, 2014.
- Skoog, D. A.; Holler, F. J.; Crouch, S. R. *Principles of Instrumental
  Analysis*, 6th/7th ed., Thomson Brooks/Cole.
- Griffiths, P. R.; de Haseth, J. A. *Fourier Transform Infrared
  Spectrometry*, 2nd ed., Wiley, 2007.
- NIST WebBook, NIST Chemistry WebBook (IR spectra): https://webbook.nist.gov
- PNNL/IR spectral libraries (condensed phase IR).
- ASTM E1421 (FT-IR spectrometer calibration).
- Hollas, J. M. *Modern Spectroscopy*, 4th ed., Wiley, 2004.
