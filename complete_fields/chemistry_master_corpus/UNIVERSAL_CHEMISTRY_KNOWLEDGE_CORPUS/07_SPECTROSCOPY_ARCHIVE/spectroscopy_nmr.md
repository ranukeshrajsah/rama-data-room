---
title: "Spectroscopy Archive — Nuclear Magnetic Resonance (NMR)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_nmr.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — Nuclear Magnetic Resonance (NMR)

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_nmr.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: Y
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D087 (NMR and Magnetic Resonance), D088 (IR/Raman/UV-Vis), D021 (General Analytical Chemistry), D047 (Cheminformatics)

---
















## 1. Scope and scientific principle

NMR spectroscopy probes nuclei with nonzero spin angular momentum in a
static magnetic field. The nuclear magnetic moment `μ = γ·I·ħ` (γ =
gyromagnetic ratio) precesses about the field at the Larmor frequency

```
ω₀ = γ·B₀   (rad s⁻¹);   ν₀ = γ·B₀/(2π)   (Hz)
```

In a field B₀, Zeeman levels split by `ΔE = γ·ħ·B₀·m_I`. Absorption of RF
photons at ν₀ causes transitions between adjacent m_I levels (Δm = ±1).
Because electrons and other nuclei shield the nucleus from B₀, the local
field is `B_local = B₀(1 − σ)` with shielding constant σ; the resonance
appears at `ν = ν_ref(1 − σ)`.

![Acid–base titration curve (weak acid + strong base)](assets/titration.png) <!-- asset:chemistry_master_corpus-titration.png -->

In modern FT-NMR the signal is not scanned: a short RF pulse (typically
~10–20 µs, ~90° flip angle) excites all nuclei simultaneously, and the
free-induction decay (FID) is Fourier-transformed to give the spectrum.
This is analogous to FT-IR but operates in the time domain.

![Arrhenius rate constant vs temperature](assets/arrhenius.png) <!-- asset:chemistry_master_corpus-arrhenius.png -->

Spin–spin coupling (J-coupling): Fermi-contact interaction between nuclear
spins splits resonances into multiplets; J (Hz) is independent of B₀ and
is the basis of connectivity analysis (COSY, HMBC, etc.).

The chemical shift δ (ppm) is the field/frequency-independent position:

```
δ = (ν_sample − ν_reference)/ν_spectrometer × 10⁶   [ppm]
```

TMS (tetramethylsilane, δ = 0 ppm) is the universal ¹H/¹³C reference.
ppm values are field-independent; Hz splittings scale with B₀.

## 2. Physical interaction

- Interaction: magnetic dipole–field coupling (Zeeman), plus scalar
  (J), dipolar (through-space, averaged to zero in solution), and
  quadrupolar (I ≥ 1) interactions.
- Photon energies: ~10⁻⁷–10⁻⁶ eV (¹H at 9.4 T, 400 MHz); utterly
  non-ionizing, non-destructive.
- Signal originates from the tiny Boltzmann population excess:
  `Δn/n ≈ γ·ħ·B₀/(2k_BT)` (~4 ppm at 400 MHz for ¹H at 300 K).
- S/N ∝ γ^(3/2)·N·B₀^(3/2)·√(number of scans); sensitivity governed by
  gyromagnetic ratio: ¹H (γ/2π = 42.577 MHz/T) > ¹⁹F (40.053) >
  ³¹P (17.235) > ¹³C (10.705) > ¹⁵N (−4.316) > ²H (6.536).

## 3. Instrumentation

| Component | Function | Notes |
|---|---|---|
| Superconducting magnet | 1.5–23.5 T (60–1000 MHz ¹H) | actively shielded; field stability ~0.1 Hz/h |
| Probe/head coil | RF transmit + receive | cryoprobes (HELIOS) give 3–4× sensitivity |
| Console/pulses | shaped pulses, phase cycling | shimming gradients |
| Shim coils | correct B₀ homogeneity | <1 ppm over sample volume for high-res |
| Solvent/lock | deuterium lock (²H) for field-frequency stabilization | essential |
| Temperature control | −150 to +150 °C typical | variable-temperature studies |
| Workstation/software | acquisition, processing (apodization, zero-fill, phase/baseline correction), structure elucidation | TopSpin, VnmrJ, Mnova, etc. |

Typical resolution: ¹H line width <1 Hz (solution, well-shimmed); ¹³C
lines several Hz. High-resolution magic-angle spinning (HR-MAS) extends NMR
to semi-solids.

## 4. Sample preparation

- Solution NMR: ~0.5–0.7 mL of solvent in 5 mm NMR tube; analyte
  1–50 mg depending on experiment.
- Deuterated solvents required for the lock and to suppress solvent signal:
  CDCl₃, DMSO-d₆, acetone-d₆, CD₃OD, D₂O, C₆D₆, CD₃CN.
- Paramagnetic impurities (O₂, metals) broaden lines — degas or add
  relaxation agents where needed.
- Chemical-shift referencing: residual solvent peak or internal standard;
  δ referenced to TMS (or solvent residual, e.g., CDCl₃ at 7.26 ppm for ¹H).
- Water suppression (presat, WATERGATE) for biofluids.
- Solid-state NMR: magic-angle spinning (MAS, 5–70 kHz), cross-polarization
  (CP), high-power decoupling; used for zeolites, polymers, membranes.
- Quantitative ¹H NMR (qNMR): long relaxation delay (≥5·T₁), 90° pulse,
  internal standard — assay-grade purity determination (USP/Ph.Eur.).

## 5. Measurement

- Pulse sequence: relax delay → 90° pulse → FID acquisition →
  Fourier transform; phase cycling suppresses artifacts.
- Relaxation: T₁ (spin–lattice, return to Boltzmann) typically 0.1–10 s
  (¹H), 1–100+ s (¹³C); T₂ (spin–spin, dephasing) shorter.
- Signal averaging: S/N ∝ √N_scans; routine ¹H needs 1–16 scans, ¹³C
  hundreds–thousands (or DEPT/INEPT sensitivity enhancement).
- 2D experiments correlate chemical shifts (¹H–¹H: COSY, TOCSY, NOESY;
  ¹H–X: HSQC, HMBC; diffusion: DOSY; exchange: EXSY/ZZ-exchange).
- Diffusion-ordered spectroscopy (DOSY) separates components by diffusion
  coefficient.

## 6. Data representation

- 1D spectrum: intensity vs. chemical shift (ppm); multiplicity (s, d, t,
  q, m) from J-coupling; integration gives relative proton counts.
- 2D spectra: contour maps of cross-peak intensity between two shift axes.
- Processing: exponential/gaussian apodization, zero-filling to ≥2× points,
  phase and baseline correction (essential for integration accuracy).

## 7. Peak interpretation — chemical-shift ranges (¹H, δ ppm vs TMS)

Ranges below are standard values for common solvents (CDCl₃ unless noted);
descriptors from Silverstein/Shetpler/Clayden and IUPAC recommendations.

| δ range (ppm) | Typical groups |
|---|---|
| 0–0.5 | TMS reference; Si–CH₃ (TMS itself 0.0); some metal alkyls |
| 0.5–1.6 | sp³ C–H: CH₃ ~0.9 (triplet in ethyl ~1.2), CH₂ ~1.2–1.4, CH ~1.5–1.6; cyclohexane 1.43 |
| 1.6–2.5 | allylic CH₃/CH₂ ~1.6–2.3; α to C=O ~2.1–2.6; Ar–CH₃ ~2.3; propargylic ~1.7–2.2 |
| 2.5–3.0 | N–CH₃ ~2.2–2.8 (N-methyl); α to heteroatom/carbonyl (~2.5–3.0); alkynyl H of internal? — propargyl ~2.5 |
| 3.0–4.2 | O–CH₃ ~3.3–3.5 (methoxy); N–CH₂ ~2.5–3.1; O–CH₂ ~3.4–3.9; α-halogen ~3.2–4.2; CHCl₃ 7.26 solvent |
| 4.2–5.0 | O–CH₂–C=O (ester/ether α) ~4.1–4.4; allylic O–CH₂ ~4.5; epoxide ~2.5–3.5 |
| 5.0–6.0 | alkene vinylic H ~4.5–6.5; cyclopropane ~0.2–0.9 |
| 6.0–8.5 | aromatic H ~6.5–8.5; benzene 7.26 (CDCl₃); pyridine α-H ~8.5; furan ~6.3–7.7 |
| 9.0–10.5 | aldehyde CHO ~9.5–10.1; formate ~8.1 |
| 10–13 | carboxylic acid OH ~10–13 (exchangeable); oxime ~10–12; phenol ~4–12 |
| variable (often 0.5–13) | OH/NH (alcohols, amines, amides) — concentration/T-dependent, often broad |
| negative/very low | metal hydrides (e.g., WH₆(PPh₃)₂ δ ~ −7), Si–H ~4–5 |

Typical J-couplings (Hz, field-independent): ³J(H–C–C–H) ~6–8 (conformationally
averaged ~7); ²J(geminal) ~12–14 (often smaller); ⁴J(allylic) ~1–3;
³J across alkene (trans ~15–18, cis ~10–12); ortho-aromatic ~7–9;
para ~2; meta ~2–3. Karplus relation: ³J depends on dihedral angle.

### ¹³C chemical-shift ranges (δ ppm vs TMS)

| δ range | Groups |
|---|---|
| 0–50 | sp³ C: CH₃ ~5–30, CH₂ ~20–45, quaternary/bridgehead higher; cyclohexane ~27 |
| 50–90 | C bonded to O/N/halogen; methoxy ~55–62; C–OH ~60–80 |
| 90–150 | sp² C: alkene ~110–150; aromatic ~120–150; C–F up to ~120 |
| 150–220 | carbonyl C: ketone/aldehyde ~190–220; ester/amide/acid ~160–180; nitrile ~115–120 |
| >220 | CO₂, CS₂, metal carbonyls ~190–230 |

DEPT distinguishes CH₃/CH₂/CH/quaternary; HSQC gives C–H one-bond
correlations; HMBC gives 2–3 bond C–H correlations (connectivity).

### Other common nuclei

- ¹⁹F: huge shift range (~−200 to +200 ppm vs CFCl₃/C₆F₆ refs);
  strong coupling to ¹H/¹³C.
- ³¹P: −300 to +300 ppm vs 85% H₃PO₄/H₃PO₄ refs; P–H coupling large (~100–500 Hz ¹J).
- ²H: used for solvent lock and isotope studies.
- ¹⁵N, ¹⁷O, ¹⁴N (quadrupolar, broad), metals (⁹⁵Mo, ¹⁹⁵Pt, etc.):
  specialized experiments.

## 8. Calibration and quantification

- Chemical-shift referencing: internal TMS or residual-solvent calibration;
  secondary referencing per IUPAC (e.g., 7.26 ppm ¹H in CDCl₃; 77.0 ppm
  ¹³C CDCl₃ triplet center).
- qNMR assay: certified internal standard (e.g., 4,4′-dimethylbenzophenone,
  benzyl benzoate), ≥5·T₁ delay or 90° pulse with adequate delay, response
  factor correction; uncertainty ~0.1–1%.
- Integration accuracy: ±1–2% with good phasing; use for ratio
  determination, not absolute assay without standards.
- T₁/T₂ measurement: inversion recovery (T₁), CPMG spin echo (T₂).
- NOE enhancement: up to γ_H/γ_X ≈ 4 for ¹³C{¹H}; used in DEPT/INEPT/NOESY.

## 9. Resolution and sensitivity

- Resolution: shimming to <1 Hz line widths; field strength sets dispersion —
  higher B₀ resolves overlapping multiplets and increases dispersion.
- Sensitivity: routine ¹H detection limit ~µg in solution; cryoprobes push to
  sub-µg; natural-abundance ¹³C needs mg–hundreds of mg or many scans.
- S/N ∝ B₀^(3/2)·√N_scans — pushing to 1 GHz+ (23.5 T) helps sensitivity and
  dispersion but costs scale steeply.
- Solid-state: ¹³C CP/MAS of natural-abundance carbon feasible at mg scale.

## 10. Limitations

- Requires nonzero nuclear spin; I = 0 nuclei (¹²C, ¹⁶O, ³²S principal
  isotopes) NMR-invisible → need isotopologues or other techniques.
- Low sensitivity vs. optical methods (Boltzmann polarization only).
- Exchangeable protons (OH/NH) give broad, position-variable signals;
  hydrogen bonding and aggregation change shifts.
- Paramagnetics broaden/shift signals (pseudo-contact shifts).
- Quadrupolar nuclei (¹⁴N, ¹⁷O, ³⁵Cl, ⁷⁹Br) give broad, often undetectable
  signals.
- Cannot directly observe bond connectivity — only through J-couplings and
  NOE/2D correlations; full structure often needs MS + IR + computation.
- Aggregation/concentration-dependent shifts in H-bonding systems.

## 11. Artifacts and pitfalls

- Solvent impurities: water in CDCl₃/DMSO gives H₂O peak ~1.5–3.5 ppm
  (position varies by solvent and temperature — check solvent residual
  tables); silicone grease ~0.1–0.3 ppm; plasticizers, Teflon.
- ¹³C satellites, spinning sidebands (MAS), probe background, rolling
  baseline from uncorrected FID truncation.
- Temperature-dependent shifts (OH/NH, exchange); convection in VT probes.
- Integration errors from overlapping signals — use resolution enhancement
  cautiously (apodization trades resolution for S/N).
- Reference errors: citing shifts vs. wrong standard, or using residual
  solvent peaks without correcting for temperature dependence.
- Over-interpreting small couplings from second-order spectra at low field.

## 12. Applications

- Structure elucidation of organic molecules, natural products, organics
  in solution (the gold standard for connectivity + stereochemistry).
- Reaction monitoring and kinetics (in situ NMR).
- Quantitative assay (qNMR, pharmacopeial purity).
- Materials: polymers (end groups, tacticity, dynamics), electrolytes,
  ionic liquids, MOFs, zeolites (solid-state).
- Biomedical: metabolomics (¹H urine/plasma profiling), drug–target binding
  (ligand-observed NMR, STD).
- Forensics: trace drug profiling, solvent impurity fingerprinting.
- Diffusion studies (DOSY) for mixture analysis.

## 13. Reference spectra records (SPEC- ids)

Standard literature values; solvents and conditions noted; sources cited.

### SPEC-000101 — Benzene, ¹H NMR (CDCl₃, 25 °C)
- δ 7.26 (singlet, 6H); aromatic ring current shifts benzene downfield.
- Status: well-established. Source: Silverstein; NMRShiftDB.

### SPEC-000102 — Ethanol, ¹H NMR (CDCl₃, 25 °C)
- δ ~1.22 (t, CH₃, 3H, ³J ≈ 7 Hz), ~3.65 (q, CH₂, 2H), ~2–4 (broad s, OH,
  exchangeable; position varies with water content).
- Status: well-established. Source: standard texts.

### SPEC-000103 — Acetone, ¹H NMR (CDCl₃)
- δ 2.09 (singlet, 6H). ¹³C: δ 30.6 (CH₃), 207.1 (C=O).
- Status: well-established. Source: NMRShiftDB; literature.

### SPEC-000104 — Residual solvent peaks (¹H, ppm, common deuterated solvents)
- CDCl₃ 7.26; DMSO-d₆ 2.50; acetone-d₆ 2.05; CD₃CN 1.94; CD₃OD 3.31;
  D₂O 4.79; C₆D₆ 7.16; THF-d₈ 3.58/1.72.
- Status: well-established; temperature-dependent (report T). Source: Gottlieb,
  *J. Org. Chem.* 1997, 62, 7512 (standard reference for solvent shifts).

### SPEC-000105 — TMS (tetramethylsilane), ¹H/¹³C reference
- ¹H δ 0.00 (singlet, 12H); ¹³C δ 0.00.
- Status: definitional. Source: IUPAC recommendations.

### SPEC-000106 — Adamantane, ¹H/¹³C NMR
- ¹H δ ~1.75 (CH₂, 12H) and ~1.87 (CH, 4H); ¹³C δ ~28.5 (CH₂), 37.8 (CH).
- Status: well-established (symmetric cage, two singlets). Source: literature.

### SPEC-000107 — p-Dichlorobenzene / common aromatic references
- p-dichlorobenzene ¹H δ ~7.10 (s, 4H); ¹³C δ ~134.5 (C–Cl), 129.2 (CH).
- Status: well-established. Source: standard shift tables.

### SPEC-000108 — Alanine (L-alanine), ¹H NMR in D₂O (pH ~6–7)
- δ ~1.47 (d, CH₃, 3H, ³J ≈ 7 Hz), ~3.77 (q, α-CH, 1H); NH₃⁺ and COO⁻
  exchange broad/not observed in D₂O.
- Status: well-established. Source: biomolecular NMR literature.

## 14. Cross-technique notes

- NMR gives connectivity/topology + dynamics; MS gives mass + formula;
  IR/Raman give functional groups; combined they routinely solve unknown
  structures.
- qNMR increasingly replaces quantitative chromatography for assay.
- Field-cycling / fast-field-cycling NMR and Overhauser DNP extend
  sensitivity to dilute/low-γ nuclei — frontier methods (D050, D055).
- Parahydrogen-induced polarization (PHIP) and SABRE give >10⁴ signal
  enhancement for reaction monitoring.

## 15. Major equations and glossary

Equations: `ν₀ = γB₀/2π`; `δ = (ν_x − ν_ref)/ν_spec × 10⁶`;
`ΔE = γħB₀m_I`; Boltzmann `Δn/n = γħB₀/(2k_BT)`;
Karplus `³J = A cos²θ + B cos θ + C`; NOE `η = γ_H/γ_X − 1`.

Glossary: Larmor frequency, chemical shift (ppm), shielding constant,
J-coupling, FID, FT-NMR, T₁/T₂, NOE, DEPT, HSQC/HMBC, COSY, DOSY, MAS,
cross-polarization, residual solvent peak, qNMR.

## 16. Bibliography (core sources)

- Levitt, M. H. *Spin Dynamics*, 2nd ed., Wiley, 2008.
- Claridge, T. D. W. *High-Resolution NMR Techniques in Organic Chemistry*,
  3rd ed., Elsevier, 2016.
- Silverstein, R. M.; Webster, F. X.; Kimler, D. J. *Spectrometric
  Identification of Organic Compounds*, 7th ed., Wiley, 2014.
- IUPAC recommendations on NMR referencing (Harris, R. K. et al.).
- Gottlieb, H. E.; Kotlyar, V.; Nudelman, A. *J. Org. Chem.* 1997, 62, 7512
  (NMR chemical shifts of common laboratory solvents).
- NMRShiftDB / SDBS spectral databases.
- ACS style guide for chemical-shift reporting.
