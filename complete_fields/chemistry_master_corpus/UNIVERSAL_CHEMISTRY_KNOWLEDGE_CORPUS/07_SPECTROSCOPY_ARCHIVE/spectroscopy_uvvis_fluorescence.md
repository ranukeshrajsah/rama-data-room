---
title: "Spectroscopy Archive — UV–Visible Absorption and Fluorescence Spectroscopy"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_uvvis_fluorescence.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — UV–Visible Absorption and Fluorescence Spectroscopy

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_uvvis_fluorescence.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: Y
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D030
  (Photochemistry and Radiation Chemistry), D055 (Photophysics and Ultrafast
  Science), D088 (IR/Raman/UV-Vis), D021 (General Analytical Chemistry),
  D032 (Chemical Biology)

---







## 1. Scope and scientific principle

UV–Vis absorption spectroscopy measures electronic transitions: promotion of
an electron from an occupied molecular orbital (HOMO or lower) to an
unoccupied orbital (LUMO or higher). The photon energy equals the
electronic transition energy:

```
ΔE = hν = hc/λ = hc·ν̃
```

Typical UV–Vis range: 190–1100 nm (≈1.1–6.5 eV). Allowed transitions for
organic chromophores are π→π* and n→π*; σ→σ* require vacuum-UV (<200 nm).
Selection rules: spin-allowed (ΔS = 0) transitions are strong
(ε ~10³–10⁵ L mol⁻¹ cm⁻¹); spin-forbidden (ΔS ≠ 0) are weak
(ε ~10⁻²–10²). Symmetry-forbidden transitions (g↔g in centrosymmetric
molecules) appear weakly via vibronic coupling.

Beer–Lambert law for dilute solutions:

```
A(λ) = log10(I₀/I) = ε(λ)·c·l
```

with ε the molar absorptivity (decadic), c in mol/L, l in cm. Deviations at
high concentration (>~0.01–0.1 M for strong absorbers) arise from
aggregation, inner-filter effects, and refractive-index changes.

Fluorescence is the spin-allowed radiative decay (S₁→S₀) following
photoexcitation; it competes with internal conversion, intersystem
crossing, and nonradiative decay. Kasha's rule: emission occurs from the
lowest excited singlet state regardless of excitation wavelength.

## 2. Physical interaction

- Interaction: electric-dipole coupling between the molecular transition
  dipole moment and the oscillating EM field.
- Photon energies: UV 3–10 eV; visible 1.6–3 eV — can drive photochemistry
  but the spectroscopic measurement itself is non-destructive (low fluence).
- Emission: fluorescence (ns lifetime, spin-allowed) vs. phosphorescence
  (µs–s, spin-forbidden, T₁→S₀); delayed fluorescence possible.

## 3. Instrumentation

### UV–Vis absorption spectrophotometer

| Component | Function | Notes |
|---|---|---|
| Source | D₂ lamp (UV, 190–400 nm) + halogen/W lamp (Vis, 320–1100 nm) | deuterium continuum below 400 nm |
| Monochromator/grating | wavelength selection | bandwidth typically 0.5–5 nm |
| Sample compartment | cuvettes, flow cells | 1 cm path standard; quartz for UV |
| Detector | photodiode array (PDA), PMT, CCD | PDA gives full spectrum per flash |
| Double-beam optics | reference + sample beams | compensates source drift |

### Fluorometer (spectrofluorometer)

| Component | Function | Notes |
|---|---|---|
| Excitation monochromator | selects λ_ex | |
| Emission monochromator | selects λ_em | usually at 90° geometry to minimize scatter |
| Lamp | xenon arc (continuous, 200–800 nm) or LED | Xe arc intensity varies with wavelength |
| Detector | PMT (red-sensitive variants) | low noise, high gain |
| Accessories | temperature control (Peltier/cryostat), polarizers, lifetime module, microplate reader | TCSPC or phase-modulation lifetime |

### Related instruments

- **Circular dichroism (CD)**: differential absorption of left/right circularly polarized light — measures chirality, protein secondary structure.
- **Circularly polarized luminescence (CPL)**: emitted light polarization.
- **Diffuse reflectance UV-Vis**: solid powders, suspensions (integrating sphere).
- **Microplate readers**: high-throughput absorbance/fluorescence assays.

## 4. Sample preparation

- Solutions: typically 1–100 µM for UV-Vis (ε·c·l ~0.1–1 AU target);
  fluorescence needs ~10–100× lower concentration (nM–µM).
- Solvent must be transparent over the measured range: water, ethanol,
  acetonitrile, hexane; avoid absorbing solvents below ~230 nm.
- Cuvettes: quartz (UV-Vis), glass OK >350 nm only; pathlengths 0.1–10 cm.
- For fluorescence: dilute to avoid inner-filter effect (A_ex < ~0.05);
  use Raman-scatter-free solvents; degas for lifetime measurements.
- Solids: diffuse reflectance with integrating sphere, or dissolve;
  thin films measured in transmission or reflection geometry.
- pH/buffer: many chromophores (indicators, proteins) are pH-sensitive.

## 5. Measurement

- Absorption: scan λ over range; record A or %T vs. λ; report λ_max,
  ε_max, and band shape (shoulder = vibronic structure or second chromophore).
- Fluorescence: fix λ_ex at absorption maximum (or shorter), scan λ_em;
  record intensity vs. λ_em; excitation spectrum by scanning λ_ex at fixed
  λ_em.
- Quantum yield Φ: photons emitted / photons absorbed; absolute method
  (integrating sphere) or relative method vs. standard (quinine sulfate in
  0.1 M H₂SO₄, Φ ≈ 0.54–0.57 at 25 °C; fluorescein, rhodamine B, etc.).
- Fluorescence lifetime τ: time-correlated single photon counting (TCSPC)
  or phase modulation; τ relates to rates `1/τ = k_f + k_nr`.
- Kinetics: stopped-flow UV-Vis/fluorescence for fast reactions (ms–µs);
  temperature-jump.

## 6. Data representation

- Absorption spectrum: A or ε vs. λ (nm) or ν̃ (cm⁻¹); Gaussian/Lorentzian
  band fits for overlapping transitions.
- Emission spectrum: intensity vs. λ_em; mirror-image rule — fluorescence
  spectrum is often approximate mirror image of absorption S₁←S₀ band
  (when ground- and excited-state geometries similar).
- Stokes shift: Δν̃ = ν̃_abs − ν̃_em (cm⁻¹) or Δλ = λ_em − λ_ex (nm);
  larger shift → more structural relaxation in S₁ (solvent reorganization,
  conformational change).
- Job plots, titration curves: binding assays via absorbance/fluorescence
  changes; Benesi–Hildebrand or nonlinear fitting.

## 7. Peak interpretation — characteristic regions

### UV–Vis absorption bands (λ_max, ε typical)

These are representative values for common chromophores; exact positions
shift with solvent, pH, and substitution. Status: well-established literature
values (standard spectroscopy texts).

| Chromophore | λ_max (nm) | ε (L mol⁻¹ cm⁻¹) | Transition | Notes |
|---|---|---|---|---|
| Benzene | 184, 204, 254 | 200 (254) | ¹Bb/¹La | weak (symmetry-forbidden, vibronically allowed) |
| Naphthalene | 275–286 | ~10,000 | ¹La/¹Lb | stronger than benzene |
| Styrene | 248–282 | ~15,000–20,000 | π→π* | conjugation extends λ |
| β-Carotene | 450, 480 | ~140,000 | π→π* | polyene, very intense |
| Retinal | ~380–500 | ~40,000 | π→π* | protonated Schiff base shifts to ~500 nm |
| Chlorophyll a | ~430, 662, 430 Soret | ~100,000 (Soret) | π→π*, Q bands | red Q band ~660 nm enables photosynthesis |
| Hemoglobin (oxy) | ~415 (Soret), 541, 577 | ~125,000 (Soret) | π→π* | Q bands in visible |
| Riboflavin (B₂) | 223, 266, 373, 444 | ~33,000 (444) | π→π* | yellow; strong blue absorption |
| NAD⁺/NADH | 260 / 340 | ~18,000 / ~6,200 | π→π* (adenine) | NADH absorbs 340 nm — classic assay |
| Tyrosine (free) | 274 | ~1,400 | π→π* | protein Tyr |
| Tryptophan (free) | 280 | ~5,500 | π→π* | protein Trp |
| Phenylalanine (free) | 257 | ~200 | π→π* | weak |
| DNA (nucleotides) | 260 | ~8,000–15,000 per base | π→π* | base stacking affects ε |
| KMnO₄ | 525 | ~2,400 | LMCT | purple solution |
| CuSO₄·5H₂O | ~800 broad | ~10–20 | d–d | pale blue, weak |
| [Fe(phen)₃]²⁺ | ~510 | ~22,000 | MLCT | tris(phenanthroline)ferroin redox indicator |
| Crystal violet | ~590 | ~110,000 | π→π* | dye |
| Fluorescein | 494 (abs), ~515 (em) | ~70,000–90,000 | π→π* | green fluorescence, pH-sensitive |
| Rhodamine B | 554 (abs), ~575 (em) | ~100,000 | π→π* | red fluorescence |
| Quinidine/quinine | ~250–350 | varies | π→π*/n→π* | quinine sulfate standard Φ ≈ 0.54 |
| Phenolphthalein | ~553 (base form) | ~30,000 | π→π* | colorimetric indicator |
| Methyl orange | ~464 (acid), ~464 (base ~464?) | — | azo π→π* | transition ~3.1–4.4 pH; exact λ_max ~460 nm acid form |

Notes on indicators: acid-base indicators are weak acids/bases whose
protonation state changes the conjugated π-system — λ_max shifts by tens
of nm across the transition (e.g., bromothymol blue ~430→615 nm).

### Fluorescence characteristics

- Quantum yield Φ ranges: 0 (non-fluorescent) to ~1 (e.g., fluorescein in
  0.1 M NaOH Φ ≈ 0.93–0.97; rhodamine 6G Φ ≈ 0.95).
- Lifetime τ: 1–10 ns typical organic fluorophores; phosphorescence
  µs–seconds; lanthanide complexes ms–seconds (long-lived, useful for
  time-gated detection).
- Brightness = ε·Φ — practical figure of merit.
- Environment sensitivity: polarity (solvatochromism), viscosity,
  pH, temperature, quenchers — basis of fluorescent sensors and
  environment-sensitive probes.

## 8. Calibration and quantification

- Wavelength accuracy: ±0.5–1 nm routine; calibrate with holmium oxide or
  didymium glass filters, or deuterium lines (486.0, 656.1 nm).
- Stray light: critical for high-absorbance samples (A > 2–3); verify with
  cutoff filters.
- Photometric accuracy: NIST/CRM neutral-density filters or K₂Cr₂O₇/
  KIO₃ solutions for A accuracy checks.
- Beer–Lambert linearity verified over working range; ε determined by
  slope of A vs. c at fixed l.
- Fluorescence quantum yield: relative method
  `Φ_x = Φ_ref·(I_x/I_ref)·(A_ref/A_x)·(n_x²/n_ref²)` (refractive-index
  correction); or absolute integrating-sphere method.
- Fluorescence intensity is not directly proportional to concentration at
  high A (inner-filter); keep A_ex, A_em < ~0.05 or correct.
- Lifetime standards: erythrosin B, NATA (N-acetyl-L-tryptophanamide),
  fluorescein for TCSPC calibration.

## 9. Resolution and sensitivity

- Spectral resolution/bandwidth: 0.5–5 nm typical; bandwidth affects band
  shape — narrow bandwidth for sharp vibronic structure, wider for S/N.
- Absorption sensitivity: ε_min detectable ~1 L mol⁻¹ cm⁻¹ at mM
  concentrations (weak chromophores need high concentration or long path).
- Fluorescence sensitivity: single-molecule detection possible with
  confocal/total-internal-reflection geometries; routine fluorometry
  ~nM–pM.
- S/N: shot-noise limited; PMT gain, integration time, scan averaging.

## 10. Limitations

- Only chromophores absorbing in 190–1100 nm detected — saturated
  hydrocarbons, many inorganics, and colorless non-chromophoric compounds
  need other methods.
- Absorbance cannot distinguish overlapping bands — mixtures need
  chemometrics or chromatography.
- Fluorescence requires a fluorophore; most molecules don't fluoresce
  (Φ ~0.001 or lower for many organics).
- Inner-filter, scattering, and Raman water band (~3400 cm⁻¹ shift ≈
  λ-dependent Raman peak) artifacts in fluorescence.
- Photobleaching under high-intensity illumination.
- Solvent effects on λ_max (solvatochromism) complicate comparison across
  solvents.
- Quantitation requires dilute, non-interacting solutions; aggregation
  (H- or J-dimers) changes spectra (e.g., dyes, porphyrins).

## 11. Artifacts and pitfalls

- Stray light causing false low absorbance at high A or short λ.
- Second-order diffraction in monochromators (grating instruments) —
  spurious peaks at 2λ.
- Bubble formation in flow cells; cuvette fingerprints/wedge.
- Fluorescence: Raman scatter peak of solvent (e.g., water Raman ~397 nm
  when excited at 350 nm), Rayleigh scatter tail, phosphorescence
  contamination, impurity fluorescence (plasticizers, solvents).
- Temperature drift of Xe lamp intensity — ratio to reference channel or
  frequent blank checks.
- Inner-filter effect at moderate absorbance; cuvette positioning errors
  in front-face vs. right-angle geometry.
- Aggregation-caused spectral shifts mistaken for chemical change.
- pH drift during measurement (CO₂ absorption) shifting indicator spectra.

## 12. Applications

- Quantitative assay: Beer–Lambert for concentration (pharma, clinical
  chemistry, environmental monitoring).
- Kinetics: stopped-flow UV-Vis/fluorescence for enzyme kinetics,
  electron transfer, protein folding.
- Molecular recognition: fluorescent sensors, DNA/RNA probes, ion
  sensors (e.g., fura-2 for Ca²⁺).
- Structural biology: protein concentration (A₂₈₀), binding studies,
  CD for secondary structure, fluorescence anisotropy, FRET.
- Materials: band-gap determination of semiconductors, thin-film
  characterization, OLED/photovoltaic absorbance.
- Environmental: nitrate/nitrite, phenols, COD surrogate assays.
- Forensics: dye/spectral fingerprinting, fluorescence of bodily fluids.

## 13. Reference spectra records (SPEC- ids)

Standard literature λ_max and ε values; conditions noted. Sources: standard
texts (Skoak/Holler/Crouch; Atkins' Physical Chemistry; IUPAC photochemistry
compendium where relevant).

### SPEC-000301 — Benzene, UV–Vis absorption (hexane/cyclohexane)
- Bands: ¹Lb 184 nm (ε ~60,000, vacuum-UV), ¹Bb ~204 nm (ε ~200),
  ¹La ~254 nm (ε ~200, vibronic structure).
- Status: well-established. Source: standard UV–Vis tables.

### SPEC-000302 — Naphthalene, UV–Vis (hexane)
- λ_max ~286, 275, 220 nm; ε ~10,000 at 286 nm region.
- Status: well-established. Source: standard tables.

### SPEC-000303 — trans-Stilbene, UV–Vis (hexane)
- λ_max ~295–300 nm (¹Bb π→π*), ~300 shoulder; ε ~25,000–30,000.
- Status: well-established. Source: photochemistry references.

### SPEC-000304 — β-Carotene, UV–Vis (hexane/ethanol)
- λ_max ~450 and ~480 nm (vibronic progression ~1400 cm⁻¹); ε ~140,000
  at 450 nm. Strongly colored (orange).
- Status: well-established. Source: standard tables.

### SPEC-000305 — Chlorophyll a, UV–Vis (diethyl ether/methanol)
- Soret band ~430 nm (ε ~10⁵), Q bands ~662 nm (red) and ~430 nm.
- Status: well-established. Source: photosynthesis literature.

### SPEC-000306 — Hemoglobin, UV–Vis (aqueous, pH 7.4)
- Soret ~415 nm (oxyHb, ε ~125,000), α/β Q bands 541 and 577 nm;
  deoxyHb Soret ~555 nm — basis of pulse oximetry.
- Status: well-established. Source: clinical chemistry references.

### SPEC-000307 — NADH, UV–Vis (aqueous)
- λ_max ~340 nm (ε ~6,220); NAD⁺ λ_max ~260 nm (ε ~18,000).
- Status: well-established. Source: biochemistry references.

### SPEC-000308 — Tryptophan, UV–Vis (aqueous)
- λ_max ~280 nm (ε ~5,500); tyrosine 274 nm (ε ~1,400); phenylalanine
  257 nm (ε ~200). Sum of Trp+Tyr+Phe absorption estimates protein
  concentration (A₂₈₀).
- Status: well-established. Source: Pace et al., *Protein Sci.* 1995,
  4, 2411 (ε₂₈₀ extinction coefficients).

### SPEC-000309 — Fluorescein, absorption + fluorescence
- Absorption λ_max ~494 nm (pH ~9–10); emission λ_max ~515–520 nm;
  quantum yield ~0.93–0.97 in 0.1 M NaOH; ε ~76,000.
- Status: well-established. Source: standard fluorophore references.

### SPEC-000310 — Quinidine sulfate / quinine sulfate, fluorescence standard
- Quinine sulfate in 0.1 M H₂SO₄: absorption ~350 nm region; emission
  ~460 nm; Φ ≈ 0.54–0.57 (25 °C); commonly used relative quantum-yield
  standard.
- Status: well-established. Source: standard fluorescence references.

### SPEC-000311 — Rhodamine B, absorption + fluorescence
- Absorption λ_max ~554 nm (aqueous); emission ~575 nm; Φ ~0.65–0.7
  (depends on solvent); ε ~100,000.
- Status: well-established. Source: standard references.

### SPEC-000312 — Phenolphthalein, UV–Vis (basic solution)
- Fuchsia form λ_max ~553 nm (ε ~30,000) in 0.1 M NaOH; colorless in acid.
- Status: well-established. Source: indicator references.

### SPEC-000313 — Methyl orange, UV–Vis
- Acid form (HIn, red) λ_max ~464 nm; base form (In⁻, yellow) ~464 nm
  with different ε; isosbestic point ~468–470 nm. pH transition 3.1–4.4.
- Status: well-established; exact λ_max values vary slightly with
  ionic strength — verify per literature before quantitative use.
  Source: standard indicator references.

### SPEC-000314 — Water Raman band (fluorescence artifact reference)
- Raman shift ~3400 cm⁻¹; with 350 nm excitation the Raman peak appears
  at ~397 nm — must be distinguished from real emission.
- Status: well-established. Source: standard Raman/fluorescence texts.

## 14. Cross-technique notes

- UV–Vis is the simplest quantitative spectroscopic technique and the
  first-line assay; fluorescence extends sensitivity by ~3 orders of
  magnitude for suitable analytes.
- CD (circular dichroism) is the standard for protein secondary structure
  and absolute configuration — related but distinct technique.
- Resonance Raman and surface-enhanced Raman (SERS) borrow electronic
  resonance for huge enhancement — see `spectroscopy_raman_epr_other.md`.
- Time-resolved fluorescence (TCSPC) resolves ns dynamics; fluorescence
  correlation spectroscopy (FCS) measures diffusion/concentration at
  single-molecule level.
- Photoinduced electron transfer (PET) sensors turn OFF fluorescence on
  analyte binding — widely used in chemosensors (D032).

## 15. Major equations and glossary

Equations: `ΔE = hc/λ = hcν̃`; Beer–Lambert `A = εcl = log₁₀(I₀/I)`;
`Φ = k_f/(k_f + k_nr)`; `τ = 1/(k_f + k_nr)`; `Φ_x = Φ_ref·(I_x/I_ref)·
(A_ref/A_x)·(n_x/n_ref)²`; Stokes shift `Δν̃ = ν̃_abs − ν̃_em`.

Glossary: chromophore, auxochrome, λ_max, ε (molar absorptivity),
isosbestic point, vibronic structure, Stokes shift, quantum yield,
lifetime (τ), inner-filter effect, solvatochromism, mirror-image rule,
Kasha's rule, CT (charge-transfer) band, d–d band, MLCT, LMCT.

## 16. Bibliography (core sources)

- Skoog, D. A.; Holler, F. J.; Crouch, S. R. *Principles of Instrumental
  Analysis*, 6th/7th ed., Thomson Brooks/Cole.
- Atkins, P.; de Paula, J. *Physical Chemistry for the Life Sciences*,
  and *Physical Chemistry* — photochemistry/absorption sections.
- Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.,
  Springer, 2006.
- Valeur, B.; Berberan-Santos, M. N. *Molecular Fluorescence*, 2nd ed.,
  Wiley-VCH, 2012.
- Silverstein, R. M.; Webster, F. X.; Kimler, D. J. *Spectrometric
  Identification of Organic Compounds*, 7th ed., Wiley, 2014.
- Pace, C. N. et al. *Protein Sci.* 1995, 4, 2411 (ε₂₈₀ protein extinction).
- IUPAC Compendium of Chemical Terminology (spectroscopy terms).
