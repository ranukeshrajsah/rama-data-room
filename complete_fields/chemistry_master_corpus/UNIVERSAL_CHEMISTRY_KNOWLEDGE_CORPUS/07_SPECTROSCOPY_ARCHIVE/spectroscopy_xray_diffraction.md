---
title: "Spectroscopy Archive — X-Ray Diffraction (XRD) and Crystallography"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_xray_diffraction.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — X-Ray Diffraction (XRD) and Crystallography

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_xray_diffraction.md`
- Technique ID prefix: `SPEC-` (reference-patterns records)
- Agent: Y (constants + spectroscopy specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D015 (Solid-State Inorganic Chemistry), D038 (Materials and Nanochemistry), D089 (X-Ray Crystallography and Diffraction), D021 (General Analytical Chemistry), D025 (Chemical Metrology)

---

## 1. Scope and scientific principle

X-ray diffraction (XRD) measures the elastic scattering of X-rays by
periodically arranged atoms in a crystal. When the path difference between
waves scattered by adjacent lattice planes equals an integer number of
wavelengths, scattered waves interfere constructively — the Bragg condition:

```
n·λ = 2·d·sin(θ)        n = 1, 2, 3, …
```

where `λ` is the X-ray wavelength, `d` the interplanar spacing, and `θ` the
Bragg angle (angle between incident beam and lattice planes; the detector
is at `2θ` in the Bragg–Brentano geometry). Equivalently, in reciprocal
space, `|Q| = 4π·sin(θ)/λ = 2π/d`.

X-rays (λ ≈ 0.1–2.5 Å for laboratory sources) match atomic spacings
(~1–10 Å), which is why X-rays — not visible light — probe crystal
structure. The diffraction pattern encodes the lattice (unit-cell
parameters) and the basis (atomic positions via structure factors).

Two regimes:

- **Single-crystal XRD (SCXRD):** a small single crystal (typically
  0.05–0.5 mm) gives a 3-D reciprocal-space dataset; structure solution by
  direct methods / charge flipping + least-squares refinement.
- **Powder XRD (PXRD):** a polycrystalline or microcrystalline sample
  gives Debye–Scherrer rings; the 1-D pattern is analyzed by indexing,
  Rietveld/Pawley refinement, or library matching.

A third regime — **small-/wide-angle X-ray scattering (SAXS/WAXS)** —
measures 10⁻³–10² nm structures (colloids, polymers, nanoparticles) and is
covered briefly in §14.

## 2. Physical interaction

- Photon energy: Cu Kα ≈ 8.05 keV (λ = 1.5418 Å); Mo Kα ≈ 17.5 keV
  (λ = 0.7107 Å); Co Kα ≈ 6.9 keV; Cr Kα ≈ 5.4 keV (λ = 2.29 Å) for Fe
  fluorescence suppression.
- Interaction: elastic (Thomson) scattering from the electron cloud of
  each atom; scattering power ∝ Z (number of electrons). Heavy atoms
  dominate; light atoms (H) scatter weakly.
- Cross-section: coherent scattering ~10⁻²⁴ cm²/atom; absorption (photoelectric
  effect) competes and produces fluorescence — this is the basis of XRF.
- No energy is deposited in elastic scattering; the process is essentially
  non-destructive for the crystal (radiation damage occurs via secondary
  photoelectric processes, especially for organics and proteins).

## 3. Instrumentation

### Laboratory powder diffractometer (Bragg–Brentano)

| Component | Function | Notes |
|---|---|---|
| X-ray tube | Cu, Mo, Co, Cr anodes, 30–50 kV, 20–40 mA | sealed tube or rotating anode |
| Monochromator | crystal monochromator (Ge, graphite) or β-filter (Ni) | removes Kβ; improves resolution |
| Optics | Göbel mirrors / parabolic multilayer mirrors, Soller slits, divergence + anti-scatter slits | parallel or parafocusing beam |
| Sample stage | flat-plate holder, zero-background Si/Si₃N₄ plate, capillary | see §4 |
| Detector | scintillation counter (NaI(Tl)), position-sensitive detector (PSD), PIXEL/MYTHEN strip detectors, CCD area detectors | modern systems use solid-state strip detectors |
| Goniometer | θ–2θ or θ–θ (fixed-θ) geometry | Bragg–Brentano most common |

Modern lab PXRD: ~1–20° 2θ/min scan rates, resolution down to
~0.02–0.05° 2θ FWHM with good optics.

### Single-crystal diffractometer

- 3- or 4-circle goniometer + area detector (CCD or CMOS, e.g., modern
  photon-counting detectors); Mo or Cu microfocus source; cryostream or
  cryostat for low-temperature data (100–300 K typical).
- A complete dataset: hundreds–thousands of reflections to θ_max ≈ 25–30°
  (Mo) or 30–40° (Cu), resolution ~0.7–0.8 Å typical for small molecules.

### Synchrotron and advanced sources

- Synchrotron beamlines provide 10²–10⁶× higher flux, tunable wavelength
  (multi-wavelength anomalous dispersion, MAD), microfocus beams
  (µm–sub-µm) for spatially resolved mapping, and time resolution for
  in-situ/operando studies.
- Laboratory microfocus sources (IμS-type, ~50 µm beam) approach
  synchrotron performance for powder work.

### Neutron diffraction (related, distinct technique)

Neutrons scatter from nuclei (not electrons), giving different contrast —
H/D visible, magnetic structure measurable, and no form-factor falloff with
Q. Heavy water D₂O is a standard solvent for protein crystallography.
See §14 for cross-references; neutron instruments are covered under D089.

## 4. Sample preparation

| Sample | Method | Notes |
|---|---|---|
| Powder (routine) | grind to <10 µm (ideally <5 µm), spread on zero-background plate or in holder, ~few mg | too large → microabsorption, peak asymmetry; too much preferred orientation → intensity errors |
| Air/moisture sensitive | sealed glass or Kapton capillary (0.3–1 mm Ø), spun during measurement to average orientation | Kapton adds broad amorphous hump ~10–25° 2θ |
| Quantitative phase analysis | internal standard (e.g., ~10 wt% NIST SRM 640 Si or corundum) or Rietveld with standard | minimizes preferred-orientation and microabsorption bias |
| Single crystal | mount on glass fiber/loop in oil or cryoprotectant; size 0.05–0.5 mm, well-formed faces | twins, disorder, and weak diffraction complicate data |
| Thin film / coating | grazing-incidence geometry (GIXRD) at low angle, ~0.5–5° incidence | surface sensitivity ~10–100 nm |
| Liquid / solution | capillary or flat cell; background subtraction essential | limited structural info; mostly amorphous halo |

## 5. Measurement

- Powder diffractometer: step scan 0.02–0.05° 2θ steps or continuous scan;
  2θ range typically 5–90° (lab Cu) or 3–150° (synchrotron); counting time
  0.5–10 s/step depending on sample.
- Single crystal: oscillation/photo (φ) scans, full sphere or hemisphere
  for Friedel coverage; exposure 0.5–60 s/frame depending on source.
- Variables: temperature (cryostats 4–800 K), atmosphere (in-situ reaction
  cells, gas flow), pressure (diamond-anvil cells to ~100+ GPa).
- Typical count times: strong lab powder pattern 1–5 min; weakly diffracting
  protein crystal days at a synchrotron.

## 6. Data representation

- **Powder:** intensity vs 2θ (or Q = 4π sinθ/λ in Å⁻¹). Peak positions
  convert to d-spacings: `d = λ/(2 sin θ)`.
- **Single crystal:** indexed reflections hkl with Miller indices, unit-cell
  parameters, intensities; structure factors F(hkl) after corrections.
- Bravais-lattice systematic absences identify space-group candidates;
  intensities give structure factors `|F|²`.

## 7. Peak interpretation

### Bragg's law and d-spacing

Each diffraction peak corresponds to a set of lattice planes (hkl). From
peak positions one obtains d-spacings, which relate to unit-cell
parameters via the metric tensor (e.g., cubic: `1/d² = (h²+k²+l²)/a²`).

### Structure factor and systematic absences

`F(hkl) = Σ_j f_j exp[2πi(hx_j + ky_j + lz_j)] exp(−B sin²θ/λ²)` where
`f_j` is the atomic scattering factor (≈ Z at low angle, decays with sinθ/λ),
`(x_j,y_j,z_j)` fractional coordinates, `B` the isotropic displacement
parameter. Systematic absences (missing classes of reflections) identify
centering and glide/screw symmetry → space-group determination.

### Powder pattern indexing and phase identification

- Indexing: assign hkl to peaks → unit cell; programs: DICVOL, TREOR,
  ITO, McMaille.
- Phase ID: match d-spacings/intensities against databases — ICDD PDF-4,
  Crystallography Open Database (COD), Materials Project, AMCSD.
- Rietveld refinement: full-pattern least-squares fit of structural model
  to observed pattern; gives lattice parameters, atomic coordinates,
  displacement parameters, phase fractions, crystallite size/strain.
- Pawley refinement: extracts integrated intensities without a structural
  model (for structure solution from powder data).

### Key numerical references

| Material | Lattice | a (Å) | Notes |
|---|---|---|---|
| Si (diamond cubic, Fd-3m) | cubic | 5.431 Å (25 °C) | NIST SRM 640d line-position standard |
| NaCl (rock salt, Fm-3m) | cubic | 5.640 Å | classic teaching sample |
| Quartz SiO₂ (P3₂21) | trigonal | a = 4.914, c = 5.405 Å | strong 100 reflection ~20.86° 2θ (Cu Kα) |
| Calcite CaCO₃ (R-3c) | trigonal/rhombohedral | a = 4.990, c = 17.062 Å | strongest line ~29.4° 2θ |
| α-Al₂O₃ corundum (R-3c) | trigonal | a = 4.759, c = 12.992 Å | SRM 676a line-position + intensity standard |
| TiO₂ rutile (P4₂/mnm) | tetragonal | a = 4.594, c = 2.959 Å | strongest line ~27.4° 2θ (110) |
| Hematite Fe₂O₃ (R-3c) | trigonal | a = 5.038, c = 13.772 Å | |
| Graphite C (P6₃/mmc) | hexagonal | a = 2.461, c = 6.708 Å | 002 at ~26.5° 2θ |
| Gold Au (Fm-3m) | cubic | 4.079 Å | NIST SRM 640c/a line standard |
| Si₃N₄ / common SRMs | — | — | SRM 660b (LaB₆) line-broadening standard |

(Values from ICDD PDF cards / COD at ~298 K; treat as nominal, not certified.)

## 8. Calibration and quantification

- **Line-position calibration:** NIST SRM 640 (Si, a certified), SRM 676a
  (Al₂O₃), SRM 660b (LaB₆, line broadening), SRM 1976b (ZnO) — used to
  correct 2θ zero shift and instrumental broadening.
- **Instrumental broadening:** described by Caglioti parameters
  `FWHM² = U·tan²θ + V·tanθ + W`; convoluted with sample size/strain
  broadening in Rietveld fits.
- **Quantitative phase analysis (QPA):** Rietveld-based; accuracy ~1–5 wt%
  with good standards, worse with severe preferred orientation or
  microabsorption. Absolute methods: spiking with internal standard.
- **Crystallite size** (Scherrer, lower bound ~5–10 nm reliable):
  `D = K·λ/(β·cosθ)`, K ≈ 0.9 (shape dependent), β = integral breadth in
  radians after instrumental correction. Microstrain ε ≈ `β·cotθ/4`.
- **Lattice parameter precision:** ~10⁻⁴–10⁻³ Å with internal standard;
  temperature must be controlled (thermal expansion ~10⁻⁵ K⁻¹).

## 9. Resolution and sensitivity

- Angular resolution: laboratory ~0.02–0.05° 2θ FWHM; synchrotron
  ~0.001–0.01° with perfect crystals/analyzers.
- d-spacing resolution at Cu Kα, 2θ = 30°: Δd/d ≈ 0.02–0.1% typical.
- Sensitivity: major/minor phase detection ~1–5 wt% routine; ~0.1 wt% with
  long scans, high flux, or resonant scattering.
- Single-crystal: intensity precision ~1–2% (good data); structure
  solution feasible to ~0.3 Å resolution for routine work.

## 10. Limitations

- Requires long-range 3-D periodic order; amorphous materials give only a
  broad halo (use PDF analysis — see §14).
- Hydrogen atoms scatter weakly → positions uncertain or invisible at
  routine resolution; neutron diffraction or low-T data needed for H-bond
  studies.
- Microabsorption and extinction bias intensities for strongly absorbing or
  perfect crystals.
- Preferred orientation in plate/needle crystallites distorts powder
  intensities → wrong phase quantification and wrong structure factors.
- Peak overlap in complex multiphase samples limits resolution of
  individual phases.
- Radiation damage for beam-sensitive samples (organics, MOFs, proteins)
  — mitigated by cryo-cooling, attenuated beams, fast detectors.
- Structure solution from powder data possible but harder (peak overlap);
  needs high-resolution synchrotron data or neutron data.

## 11. Artifacts and pitfalls

- **Preferred orientation:** plates/needles align → (00l) intensities
  anomalously high; rotate/spin sample, use capillary, or model in
  Rietveld (March–Dollase).
- **Fluorescence background:** Fe-containing samples with Cu Kα → huge
  background; switch to Co or Cr anode, or use ψ-geometry / crystal
  monochromator on diffracted beam.
- **Amorphous hump:** glass capillaries, Kapton, polymer binders → broad
  hump ~15–35° 2θ (Cu Kα); subtract or avoid.
- **Specimen displacement / transparency:** flat-plate samples off the
  focusing circle → peak shift ∝ cosθ error; use zero-background plates or
  correct in refinement.
- **Kα₂ doublets:** unresolved at low angle, resolved at high angle →
  asymmetric peaks; strip Kα₂ (Rachinger) or include in profile function.
- **Multiple phases / impurities:** unindexed peaks flagged in Pawley fit;
  check against common contaminants (Si from grinding, Al₂O₃ from mortar).
- **Temperature gradients / non-equilibrium:** in-situ cells can give
  gradients across the sample → broadened peaks.
- **Twinning in SCXRD:** non-merohedral twins give split/elongated
  reflections; detect via twin-law refinement.

## 12. Applications

- Phase identification of unknown crystalline solids (minerals, salts,
  polymorphs, catalysts, MOFs, pharmaceuticals).
- Crystal structure determination: SCXRD → full 3-D atomic structure
  (coordinates, bond lengths, thermal parameters); the definitive method
  for small molecules and ordered materials.
- Lattice-parameter measurement → thermal expansion, solid solutions,
  pressure/temperature phase transitions.
- Crystallite size and microstrain (Scherrer/Williamson–Hall/Rietveld).
- Quantitative phase analysis in geology, cement, metallurgy, batteries.
- In-situ/operando diffraction: battery cycling, catalysis, high-pressure
  phases, MOF breathing, protein crystallography (synchrotron, cryo).
- Texture analysis (pole figures) for rolled/forged metals.
- Pair distribution function (PDF) analysis of nanocrystalline/amorphous
  materials (total scattering).
- Residual stress measurement (sin²ψ method) in engineering materials.

## 13. Reference patterns records (SPEC- ids)

### SPEC-000401 — Silicon powder, NIST SRM 640d (line-position standard)
- Cubic diamond, Fd-3m, a = 5.431 Å (certified at 22.5 °C).
- Strongest lines (Cu Kα, 2θ): 28.44° (111), 47.30° (220), 56.12° (311),
  69.13° (400), 76.38° (331), 87.55° (422), 94.95° (511/333),
  106.70° (440), 114.08° (531), 127.55° (620).
- Status: certified reference material. Source: NIST SRM 640d certificate.

### SPEC-000402 — α-Al₂O₃ corundum, NIST SRM 676a (intensity + position)
- Trigonal R-3c, a = 4.759 Å, c = 12.992 Å.
- Strongest lines (Cu Kα): 25.58° (012), 35.15° (104), 37.78° (110),
  43.36° (113), 52.55° (024), 57.50° (116), 61.30° (214), 66.52° (300),
  68.21° (119), 77.24° (220), 80.79° (0062).
- Status: certified reference material. Source: NIST SRM 676a certificate.

### SPEC-000403 — Quartz (SiO₂), P3₂21, common phase-ID reference
- a = 4.913 Å, c = 5.405 Å; α = 120°.
- Strongest lines (Cu Kα): 20.86° (100), 26.64° (101), 36.54° (110),
  39.47° (102), 40.30° (111), 42.45° (200), 45.79° (201), 50.13° (112),
  54.88° (003), 55.34° (210), 59.96° (211), 67.74° (212), 68.14° (203),
  68.32° (301).
- Status: well-established. Source: ICDD PDF-00-046-1045; COD.

### SPEC-000404 — Calcite (CaCO₃), R-3c, common carbonate reference
- a = 4.990 Å, c = 17.062 Å.
- Strongest lines (Cu Kα): 23.06° (012), 29.41° (104), 31.45° (006),
  35.97° (110), 39.43° (113), 43.16° (202), 47.12° (024), 48.51° (116),
  56.47° (300), 57.42° (214), 60.68° (119), 61.35° (217), 72.92° (0012).
- Status: well-established. Source: ICDD PDF-00-005-0586; COD.

### SPEC-000405 — Rutile TiO₂, P4₂/mnm, anatase/rutile pair reference
- a = 4.594 Å, c = 2.959 Å.
- Strongest lines (Cu Kα): 27.45° (110), 36.09° (101), 39.19° (200),
  41.23° (111), 44.05° (210), 54.32° (211), 56.64° (220), 62.74° (002),
  64.04° (310), 69.01° (301), 69.79° (112), 76.95° (202), 77.36° (321).
- Anatase TiO₂ (I4₁/amd, a = 3.785, c = 9.514 Å) main lines: 25.28° (101),
  37.80° (004), 48.05° (200), 53.89° (105), 55.06° (211), 62.12° (204),
  68.78° (116), 70.31° (220), 75.03° (215).
- Status: well-established. Source: ICDD PDF-00-021-1276 (rutile),
  PDF-00-021-1272 (anatase); COD.

### SPEC-000406 — Hematite (α-Fe₂O₃), R-3c, iron-oxide reference
- a = 5.038 Å, c = 13.772 Å.
- Strongest lines (Cu Kα): 24.19° (012), 33.15° (104), 35.61° (110),
  40.85° (113), 49.48° (024), 54.09° (116), 57.59° (214), 62.45° (300),
  63.99° (119), 71.92° (220), 75.45° (322).
- Status: well-established. Source: ICDD PDF-00-033-0664; COD.

### SPEC-000407 — Graphite, P6₃/mmc, carbon reference
- a = 2.461 Å, c = 6.708 Å.
- Strongest lines (Cu Kα): 26.55° (002), 42.44° (100), 44.55° (101),
  50.54° (102), 54.69° (004), 77.47° (110), 80.59° (103).
- Status: well-established. Source: ICDD PDF-00-041-1487; COD.

### SPEC-000408 — NaCl (halite), Fm-3m, classic ionic-crystal reference
- a = 5.640 Å.
- Strongest lines (Cu Kα): 31.70° (200), 45.45° (220), 56.55° (222),
  66.27° (400), 75.29° (331/420), 83.34° (422), 90.90° (440), 98.20° (511/333).
- Status: well-established. Source: ICDD PDF-00-005-0628; COD.
