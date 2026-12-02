---
title: "Spectroscopy Archive — Raman, Electron Paramagnetic Resonance (EPR), and Other Techniques"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/07_SPECTROSCOPY_ARCHIVE/spectroscopy_raman_epr_other.md
document_type: document
last_reviewed: 2026-11-24
---
# Spectroscopy Archive — Raman, Electron Paramagnetic Resonance (EPR), and Other Techniques

- Archive: 07_SPECTROSCOPY_ARCHIVE
- File: `spectroscopy_raman_epr_other.md`
- Technique ID prefix: `SPEC-` (reference-spectra records)
- Agent: Y (constants + spectroscopy specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Cross-references: D010 (Spectroscopy and Molecular Spectrometry), D088 (IR/Raman/UV-Vis), D089 (X-Ray Crystallography), D090 (Microscopy/Surface Analysis), D014/D069 (bioinorganic / artificial metalloenzymes — EPR applications)

---

## Part A — Raman Spectroscopy

### A.1 Scope and scientific principle

Raman spectroscopy measures the inelastic scattering of photons by
molecular vibrations. The incident photon (usually visible/NIR laser)
exchanges energy with a vibrational mode; the scattered photon is
shifted in frequency by the vibrational frequency:

```
ν̃_scattered = ν̃_laser ∓ ν̃_vib
```

- **Stokes lines** (ν̃_vib subtracted): lower energy, always present,
  more intense — the conventional Raman spectrum.
- **Anti-Stokes lines** (ν̃_vib added): higher energy, much weaker
  (Boltzmann population factor exp(−hcν̃/kT)); used for temperature
  measurement and very low-frequency modes.

Selection rule: the vibration must change the molecular polarizability
(∂α/∂Q ≠ 0). This complements IR (∂μ/∂Q ≠ 0): for centrosymmetric
molecules the rules are mutually exclusive, so IR and Raman together give
complete vibrational coverage. Bonds like C=C, C≡N, S–S are often
Raman-active but IR-weak — the classic complement to `spectroscopy_ir.md`.

Resonance Raman: when the laser frequency approaches an electronic
transition of a chromophore, modes of that chromophore are enhanced
10²–10⁶× — used for metalloproteins, carotenoids, and resonance-enhanced
trace analysis.

### A.2 Physical interaction

- Scattering cross-section: ~10⁻³⁰ cm²/molecule — roughly 10⁶× weaker
  than IR absorption, which is why Raman needs lasers and long
  integration times.
- Photon energies: visible/NIR lasers 400–1064 nm (Nd:YAG 1064, HeNe
  632.8, Ar⁺ 514.5/488, diode 785 nm, frequency-doubled variants).
- Fluorescence competes strongly: most organic molecules fluoresce under
  visible excitation; NIR (785–1064 nm) and FT-Raman (Nd:YAG 1064 nm +
  notch filter) reduce it.
- Non-destructive; no vacuum required; micro-Raman reaches ~1 µm spatial
  resolution (diffraction-limited, confocal).

### A.3 Instrumentation

| Component | Function | Notes |
|---|---|---|
| Laser | excitation source (gas-ion, DPSS diode, Ti:Sapphire) | power 1–500 mW at sample; too much → heating/degradation |
| Monochromator / filters | reject Rayleigh line: notch filter, edge filter, triple-grating monochromator | FT-Raman uses interferometer + notch filter |
| Spectrometer | Czerny–Turner or concave holographic grating; 300–2400 grooves/mm | resolution 1–8 cm⁻¹ typical |
| Detector | CCD (back-thinned, deep-depletion for NIR), InGaAs (NIR to ~2.5 µm), PMT | cooled CCDs for weak signals |
| Microscope | confocal Raman microscope (50–100× objectives) | spatial resolution ~0.5–1 µm lateral, ~1–2 µm axial |
| SERS substrate | Au/Ag nanoparticles or roughened electrodes | enhancement 10⁶–10¹⁴× (electromagnetic + chemical) |

### A.4 Sample preparation

| State | Method | Notes |
|---|---|---|
| Solid powder | glass vial, pressed pellet, or on glass slide | fluorescence from impurities can swamp signal — use NIR |
| Liquid | glass capillary or quartz cuvette | solvent Raman bands must be subtracted; water is weak Raman scatterer (advantage vs IR) |
| Aqueous solution | quartz cuvette, 785/1064 nm excitation | water Raman band ~3400 cm⁻¹ (O–H stretch) and ~1640 cm⁻¹ (bend) |
| Micro-sample / single crystal | confocal microscope, 532/633/785 nm | non-destructive, in-situ in cells |
| SERS | drop-cast analyte onto Au/Ag colloid or nanostructured substrate, ~µM–nM sensitivity | substrates batch-variable → calibration hard |
| High-pressure / in-situ | diamond-anvil cell (DAC), heated stage, electrochemical cell | DAC: Raman through diamond window |

### A.5 Measurement

- Grating spectrometers: fixed-grating array, 1–30 s per spectrum;
  range typically 100–4000 cm⁻¹ (some to 50 cm⁻¹ low-frequency).
- FT-Raman: interferometer-based, 1064 nm Nd:YAG laser, resolution
  4–16 cm⁻¹; historically favored for fluorescence rejection.
- Confocal mapping: point-by-point raster, ~1 µm steps, 1–10 s/point —
  hyperspectral Raman imaging.
- Laser power control critical: biological samples degrade above
  ~1–5 mW at focus; use spinning cells or line-focus.

### A.6 Data representation

- Plot intensity vs Raman shift (cm⁻¹), Stokes side; anti-Stokes on
  negative shift axis. Units are wavenumber, identical scale to IR.
- Cosmic-ray spikes: sharp single-pixel artifacts removed by
  multi-scan comparison or median filtering.
- Baseline: broad fluorescence background — polynomial or ALS
  (asymmetric least squares) correction before peak picking.

### A.7 Peak interpretation — characteristic regions

Values are typical ranges for neat/liquid or aqueous samples at ambient
conditions; guides, not absolute positions.

| Region (cm⁻¹) | Assignments | Examples |
|---|---|---|
| 4000–3000 | O–H, N–H stretches | water ~3400 (broad), alcohol ~3350–3200 |
| 3100–2800 | C–H stretches | CH₃ ~2960/2870, CH₂ ~2925/2850 |
| 2300–2100 | triple bonds | C≡N ~2250, C≡C ~2100–2260, N₃ ~2100 |
| 1800–1650 | C=O, C=C | carbonyl ~1700, amide I ~1650, amide III ~1300 |
| 1600–1300 | ring modes, C=C | aromatic ring ~1600, 1580, 1500, 1450 |
| 1300–900 | C–O, C–N, C–S | ethanol C–O ~1050, C–S ~650–700 |
| 900–400 | skeletal, lattice | Si–O–Si ~460–490, metal–O lattice modes |
| <200 | lattice, phonons | perovskite modes, low-frequency biomolecular |

Mutual-exclusion examples: ethylene C=C stretch IR-inactive, Raman at
~1623 cm⁻¹ (gas) — strong Raman line; CO₂ symmetric stretch IR-inactive,
Raman ~1388 cm⁻¹ (Fermi dyad with 1285 cm⁻¹ overtone).

### A.8 Calibration and quantification

- Wavenumber calibration: neon/argon emission lines or polystyrene /
  silicon standards (Si 520.7 cm⁻¹ line is a common Raman shift standard).
- Intensity calibration: NIST-traceable intensity standards exist but are
  not routine; quantitative Raman requires internal standards because
  collection efficiency varies with focus, substrate, and instrument.
- Quantitative analysis: Beer–Lambert-like `I = k·c` with calibration
  curve; matrix effects (fluorescence, inner filter) complicate.

### A.9 Resolution and sensitivity

- Spectral resolution: 1–4 cm⁻¹ routine; high-resolution systems ~0.5 cm⁻¹.
- Sensitivity: neat/bulk ~µg; SERS ~nM–pM for resonant analytes;
  resonance Raman ~nM for chromophores; single-molecule SERS ~fM–aM
  reported (specialized).
- Spatial resolution: diffraction-limited ~0.5–1 µm (visible); ~1–2 µm
  axial in confocal mode.

### A.10 Limitations

- Weak scattering → long integration; fluorescence can overwhelm.
- Laser heating/degradation of samples; photo-induced chemistry.
- Quantitative comparison across instruments/samples unreliable
  (instrument response, focus, substrate).
- SERS enhancement varies by orders of magnitude between hotspots —
  spot-to-spot irreproducibility.
- Low-frequency modes (<200 cm⁻¹) hard to access (Rayleigh rejection).
- Spatial resolution limited by diffraction; super-resolution Raman
  (STED-Raman) is research-stage.

### A.11 Artifacts and pitfalls

- **Fluorescence background:** broad hump; use NIR excitation, SERS
  quenching, or photobleaching (pre-irradiation).
- **Cosmic rays:** sharp spikes; remove by comparing scans.
- **Laser-induced heating:** thermal shifts and sample damage; defocus,
  lower power, or cooled cell.
- **Solvent bands:** water ~3400/1640 cm⁻¹; subtract reference spectrum.
- **SERS substrate variability:** colloid aggregation state changes
  enhancement; use freshly prepared, standardized substrates.
- **Photodegradation:** extended exposure bleaches fluorophores or
  decomposes analytes; use time-series and lowest practical dose.

### A.12 Applications

- Complementary vibrational spectroscopy to IR (symmetric bonds, aqueous
  samples, carbon materials).
- Materials characterization: graphene (G/D bands), carbon nanotubes,
  perovskites, battery electrodes (operando Raman), catalysts.
- Pharmaceutical polymorph ID, counterfeit detection, art conservation.
- Biological: single-cell Raman, tissue imaging, drug distribution,
  bacterial identification (SERS).
- SERS trace analysis: forensics, food safety, environmental contaminants.
- High-pressure physics, mineralogy (in-situ DAC), planetary science.

## Part B — Electron Paramagnetic Resonance (EPR / ESR)

### B.1 Scope and scientific principle

EPR spectroscopy detects species with unpaired electrons: transition-metal
ions, organic radicals, triplet states, defect centers, and spin probes.
The unpaired electron has spin S = 1/2 and magnetic moment
`μ = −g·μB·S`, where `μB = eħ/(2me)` is the Bohr magneton and g the
spectroscopic splitting factor (~2.0023 for a free electron).

In a static magnetic field B₀, the Zeeman interaction splits the ms = ±1/2
levels by `ΔE = g·μB·B₀`; microwave photons (X-band ~9.5 GHz, ~0.34 cm⁻¹)
drive the transition when `hν = g·μB·B₀`. Resonance field
`B₀ = hν/(g·μB)` ≈ 340 mT for g = 2 at X-band.

### B.2 Physical interaction

- Microwave absorption by electron magnetic dipole — weak interaction,
  requiring ~10⁹–10¹² spins minimum for routine detection.
- Hyperfine coupling: unpaired electron interacts with nuclear spins
  (¹H, ¹⁴N, ³¹P, metal nuclei) → splitting of resonance lines by
  `A` (hyperfine constant, MHz or mT).
- g-anisotropy: g-tensor components gx, gy, gz differ for non-cubic
  sites → powder spectra are broadened envelopes, not sharp lines.
- Zero-field splitting (ZFS): for S > 1/2 (triplet, high-spin Fe/Mn),
  D and E parameters split ms levels even without B₀.

### B.3 Instrumentation

| Component | Function | Notes |
|---|---|---|
| Magnet | electromagnet or superconducting, 0–1.5 T typical | field modulation coils (100 kHz) for lock-in detection |
| Microwave source | klystron/Gunn diode at 9.5 GHz (X-band), 34 GHz (Q-band), 250 GHz (high-field) | frequency determines sensitivity/resolution |
| Resonator/cavity | rectangular or loop-gap resonator, high Q | sample in node of microwave B₁, antinode of E |
| Detector | crystal detector + lock-in amplifier at modulation frequency | first/second derivative spectra |
| Cryostat | 4–300 K | low T required for many transition-metal centers |
| Pulsed EPR | arbitrary waveform generator, fast digitizer | ESEEM, ENDOR, DEER for structure/distance |

### B.4 Sample preparation

- Solid powders/films: ~10–100 mg in quartz/EPR tube; avoid metallic
  contaminants (Fe in glassware, Cu wire) — use quartz, PTFE.
- Solutions: aqueous or organic solvents; ~0.1–10 mM for organic radicals.
- Frozen solutions: glass-forming solvents (glycerol/water, toluene,
  MTHF) to prevent crystallization and reduce motional narrowing.
- Single crystals: oriented samples for g-tensor/A-tensor analysis.
- Spin traps: DMPO, TEMPOL, PBN added to short-lived radicals.

### B.5 Measurement

- Continuous-wave (CW): field swept at fixed microwave frequency;
  modulation amplitude ~0.1–1 mT; typical sweep 0–600 mT.
- Pulsed: two-pulse echo (ESE), three-pulse ESEEM, four-pulse HYSCORE,
  DEER (double electron–electron resonance) for 1.5–8 nm distances.
- ENDOR (electron nuclear double resonance): NMR frequencies of coupled
  nuclei via EPR detection — identifies ligand atoms.

### B.6 Data representation

- CW EPR: first-derivative (or second-derivative) signal vs magnetic
  field (mT) or g-value; integration gives absorption spectrum.
- g-value scale: `g = hν/(μB·B_res)`; X-band g ≈ 2.00 center.
- Pulsed: echo intensity vs delay time → relaxation rates T1, T2;
  frequency-domain ESEEM spectra show nuclear Larmor frequencies.

### B.7 Peak interpretation

- **g-value:** free electron g = 2.0023; shifts from spin–orbit coupling:
  organic radicals ~2.003–2.006; transition metals vary widely (Fe³⁺
  high-spin g ≈ 2.0–9.7 depending on site; Cu²⁺ g⊥ ~2.05–2.40,
  g∥ ~2.20–2.45; Mn²⁺ g ≈ 2.00 with six-line hyperfine ~80–100 G).
- **Hyperfine splitting:** n equivalent nuclei of spin I give 2nI+1 lines;
  e.g., ·CH₃ triplet (3 lines, a ≈ 23 G); nitroxide triplet (¹⁴N, I=1).
- **Linewidth:** exchange narrowing/broadening, unresolved hyperfine from
  many nuclei → broad Gaussian/Lorentzian envelopes.
- **ZFS:** high-spin systems (Fe³⁺ S=5/2, Mn²⁺ S=5/2, Ni²⁺ S=1) show
  complex spectra requiring simulation (EasySpin, Spin Hamiltonian fit).

### B.8 Calibration and quantification

- g-value calibration: diphenylpicrylhydrazyl (DPPH) standard,
  g = 2.0036, B ≈ 339 mT at X-band — field/frequency standard.
- Spin quantitation: double integration of absorption spectrum vs
  standard (TEMPOL, CuSO₄ solution) — accuracy ~10–20%.
- ESEEM/ENDOR: hyperfine and nuclear quadrupole couplings extracted
  from frequency spectra; no simple "calibration" — simulation required.

### B.9 Resolution and sensitivity

- Field resolution: ~0.01–0.1 mT achievable; typical X-band linewidths
  0.1–10 mT.
- Frequency resolution (pulsed): ~MHz for hyperfine; sub-MHz with
  high-field (250 GHz) and shaped pulses.
- Sensitivity: ~10⁹ spins (CW X-band); ~10¹¹–10¹² for high-field;
  pulsed EPR more sensitive for narrow lines; DEER ~10⁹–10¹⁰ pairs.

### B.10 Limitations

- Requires unpaired electrons — diamagnetic molecules invisible.
- Many biological systems have low steady-state radical concentrations
  (~nM–µM) → need spin traps or accumulation.
- g-anisotropy and ZFS broaden powder spectra → complex simulation.
- Relaxation times vary widely; pulsed methods fail for very short T2
  (<100 ns) systems.
- Quantitation is approximate; spin counting has ~10–20% uncertainty.
- High-spin systems (S > 1/2) have complex spectra hard to interpret
  without simulation.

### B.11 Artifacts and pitfalls

- **Metal contamination:** Fe/Cu in solvents, glassware, or sample
  holders gives spurious signals — use ultrapure reagents, quartz.
- **Modulation sidebands:** overmodulation distorts line shapes;
  use < linewidth/2 modulation amplitude.
- **Saturation:** too much microwave power broadens/distorts lines —
  reduce power, check power saturation curves.
- **Baseline drift:** field-dependent cavity background; use
  field-modulated detection and baseline correction.
- **Power saturation in quantitation:** integrate at unsaturated
  conditions or extrapolate.

### B.12 Applications

- Metalloprotein characterization: Fe–S clusters, heme proteins,
  nitrogenase, hydrogenases (EPR identifies oxidation states,
  spin states, ligand environments).
- Radical chemistry: transient intermediates in enzymes, polymerization,
  atmospheric chemistry.
- Materials: defects in semiconductors, graphene, battery materials;
  paramagnetic dopants in catalysts.
- Spin labeling: site-directed spin labeling (SDSL) for protein
  structure/dynamics; DEER distance measurements 1.5–8 nm.
- Medical: oxidative stress markers (ascorbyl radical, nitroxides);
  EPR dosimetry for radiation therapy.
- Catalysis: paramagnetic intermediates, oxygen activation mechanisms.

## Part C — Other Techniques (Brief)

### C.1 Mössbauer spectroscopy

- Resonant absorption of γ-rays (~14.4 keV for ⁵⁷Fe) by nuclei;
  measures hyperfine interactions: isomer shift (δ), quadrupole
  splitting (ΔEQ), magnetic hyperfine field (Bhf).
- Applications: iron-containing compounds, minerals, catalysts;
  oxidation-state and spin-state identification.
- Limitations: requires specific isotopes (⁵⁷Fe, ¹¹⁹Sn, ¹²¹Sb, etc.),
  cryogenic temperatures for many samples, small cross-section.

### C.2 X-ray photoelectron spectroscopy (XPS) and UPS

- Measures kinetic energy of photoelectrons ejected by X-rays
  (XPS) or UV (UPS); gives surface elemental composition and
  chemical states via binding-energy shifts.
- Surface sensitivity ~1–10 nm; quantitative ~1 at% detection.
- UPS gives valence-band structure; XPS gives core-level shifts
  for oxidation-state analysis.

### C.3 Circular dichroism (CD) and optical rotatory dispersion (ORD)

- Measures differential absorption of left- vs right-circularly
  polarized light; reports on chirality and secondary structure
  (α-helix, β-sheet) in proteins, chiral molecules.
- Far-UV CD (190–250 nm) → protein secondary structure; near-UV
  (250–320 nm) → aromatic environment; visible CD → metal complexes,
  pigments.
- Vibrational CD (VCD) and Raman optical activity (ROA) extend to
  vibrational modes.

### C.4 Terahertz spectroscopy

- 0.1–10 THz (3–300 cm⁻¹); probes intermolecular vibrations,
  hydrogen-bonding networks, phonons in molecular crystals.
- Time-domain THz (TDS) uses femtosecond pulses; imaging and
  security applications.

### C.5 Nuclear quadrupole resonance (NQR) and related

- Pure NQR (no magnetic field) measures quadrupole coupling of
  nuclei with spin > 1/2 (¹⁴N, ³⁵Cl, ⁶³Cu); used for explosives
  detection, solid-state structure.
- Nuclear Overhauser effect (NOE) in NMR → see spectroscopy_nmr.md.

## 13. Reference spectra records (SPEC- ids)

### SPEC-000501 — Silicon wafer, Raman (520.7 cm⁻¹ calibration line)
- Single sharp line at 520.7 cm⁻¹ (first-order Si phonon);
  weak second-order features ~960–980, 1150 cm⁻¹.
- Status: certified wavenumber standard. Source: ASTM E1840;
  common Raman calibration.

### SPEC-000502 — Polystyrene film, Raman (wavenumber + intensity standard)
- Strong bands: ring breathing ~1001 cm⁻¹ (very strong), aromatic
  C=C ~1601, 1583, 1493, 1452; aliphatic C–H ~2850–3100; C–H bends
  ~1031, 906; skeletal ~621, 550, 400.
- Status: well-established standard. Source: ASTM E1840; Sadtler.

### SPEC-000503 — Graphene, monolayer on SiO₂/Si (G/D bands)
- G band ~1580 cm⁻¹ (E₂g phonon); 2D band ~2680 cm⁻¹ (shape depends
  on layer count: single Lorentzian for monolayer, split/multi-peak
  for bilayer+); D band ~1350 cm⁻¹ (defects, absent in pristine
  graphene); D′ ~1620, G′ ~2450.
- Status: well-established. Source: Ferrari & Robertson, Phys. Rev.
  B 61, 14095 (2000); Dresselhaus et al., Carbon 2006.

### SPEC-000504 — Carbon nanotube (SWCNT), radial breathing + G/D
- Radial breathing mode (RBM) ~100–300 cm⁻¹ (diameter-dependent:
  ω_RBM ≈ 223.5/d_t nm·cm⁻¹ for bundled SWCNTs); G band ~1590;
  D band ~1350.
- Status: well-established. Source: Dresselhaus et al., Carbon 2006.

### SPEC-000505 — Water, Raman (liquid, 25 °C)
- O–H stretch ~3400 cm⁻¹ (broad); bending ~1640 cm⁻¹; libration
  ~200 cm⁻¹; combination ~2100 cm⁻¹.
- Status: well-established. Source: NIST WebBook; Walrafen.

### SPEC-000506 — Diamond, Raman (first-order + second-order)
- First-order diamond phonon at 1332 cm⁻¹ (sharp, strong);
  second-order bands ~1950–2660 cm⁻¹ (broad).
- Status: well-established. Source: standard reference; NIST.

### SPEC-000507 — Hemoglobin (oxy- and deoxy-), resonance Raman
- Oxy-Hb: ν₄ ~1375 cm⁻¹ (Fe–N stretch), ν₃ ~1505 cm⁻¹ (C–C stretch),
  ν₂ ~1580 cm⁻¹; deoxy-Hb: ν₄ ~1355, ν₃ ~1490, ν₂ ~1560.
- Resonance enhancement with Soret band (~415 nm) excitation.
- Status: well-established. Source: Spiro & Kozlowski, Acc. Chem.
  Res. 1976; standard bioinorganic references.

### SPEC-000508 — DPPH (diphenylpicrylhydrazyl), EPR g-value standard
- g = 2.0036; X-band B_res ≈ 339 mT; single narrow line,
  no hyperfine (unpaired electron delocalized over phenyl rings).
- Status: certified standard. Source: NIST; Poole & Owens EPR texts.

### SPEC-000509 — Mn²⁺ in MgO (or aqueous MnSO₄), EPR hyperfine standard
- g ≈ 2.00; six-line hyperfine pattern from ⁵⁵Mn (I = 5/2);
  A ≈ 80–100 G (8–10 mT) depending on host.
- Status: well-established. Source: standard EPR texts.

### SPEC-000510 — TEMPOL (4-hydroxy-2,2,6,6-tetramethylpiperidine-1-oxyl)
stable nitroxide radical
- g ≈ 2.0058; ¹⁴N triplet hyperfine a_N ≈ 15–16 G (1.5–1.6 mT);
  used for spin quantitation standards.
- Status: well-established. Source: standard EPR quantitation
  protocols.

### SPEC-000511 — Fe³⁺ high-spin in rhombic site (e.g., FeCl₃·6H₂O), EPR
- g values vary: g⊥ ~4.3, g∥ ~9.7 (rhombic); broad features;
  ZFS parameters D ~0.1–1 cm⁻¹, E/D ~0.1–0.3.
- Status: well-established. Source: standard bioinorganic EPR texts.

### SPEC-000512 — α-Helical protein, far-UV CD
- Double minimum at ~208 and ~222 nm; [θ] ~ −30,000 to −40,000
  deg·cm²/dmol per residue for pure α-helix; positive band ~190 nm.
- Status: well-established. Source: Greenfield, Rev. Biophys.
  Chem. 2006; standard CD references.

### SPEC-000513 — β-Sheet protein, far-UV CD
- Single minimum ~218 nm; [θ] ~ −15,000 to −25,000 deg·cm²/dmol;
  positive band ~195 nm.
- Status: well-established. Source: standard CD references.

## 14. Cross-technique notes

- **IR vs Raman:** complementary selection rules; Raman for aqueous
  samples, symmetric bonds, carbon materials; IR for polar bonds,
  functional-group ID. See `spectroscopy_ir.md`.
- **Raman vs SERS:** SERS is surface-enhanced Raman on plasmonic
  substrates — same selection rules, 10⁶–10¹⁴× enhancement, trace
  sensitivity, but substrate-dependent reproducibility.
- **EPR vs NMR:** EPR detects unpaired electrons (paramagnetic), NMR
  detects NMR-active nuclei (¹H, ¹³C, ¹⁵N, ³¹P, metals); both use
  magnetic resonance but different energy scales (microwave vs radio).
- **Mössbauer vs EPR:** Mössbauer probes nuclear hyperfine interactions
  of specific isotopes (⁵⁷Fe); EPR probes electron spin — complementary
  for iron speciation.
- **XPS vs XRD:** XPS gives surface chemical states (nm depth);
  XRD gives bulk crystal structure — see `spectroscopy_xray_diffraction.md`.
- **CD vs UV-Vis:** CD measures differential absorption of circularly
  polarized light — reports on chirality and secondary structure, not
  just electronic transitions.
- **SAXS/WAXS:** small-/wide-angle X-ray scattering covers 10⁻³–10² nm
  structures (colloids, polymers, nanoparticles) — distinct from
  crystallographic XRD which needs long-range order.
- **Neutron diffraction:** complementary to XRD for H/D contrast,
  magnetic structure, and light-element localization — see D089.

## 15. Major equations and glossary

Equations:
- Raman shift: `ν̃_scattered = ν̃_laser ∓ ν̃_vib`
- Stokes/anti-Stokes ratio: `I_AS/I_S = (ν_AS/ν_S)⁴·exp(−hcν̃_vib/kT)`
- EPR resonance: `hν = g·μB·B₀`; `B₀ = hν/(g·μB)`
- Bohr magneton: `μB = eħ/(2me)`
- Hyperfine splitting: `ΔB = A/gμB`
- Scherrer (crystallite size): `D = K·λ/(β·cosθ)`

Glossary: Stokes/anti-Stokes scattering, Raman shift, resonance Raman,
SERS, surface-enhanced Raman, EPR/ESR, g-factor, g-tensor, hyperfine
coupling, ZFS, DPPH, TEMPOL, spin trap, ESEEM, ENDOR, DEER, SDSL,
Mössbauer, isomer shift, quadrupole splitting, XPS, UPS, CD, ORD,
terahertz, NQR, SAXS, WAXS, PDF.

## 16. Bibliography (core sources)

- Ferris, G. R. P.; Gibson, G. P. *Practical Raman Spectroscopy*, Academic Press, 2005.
- McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*, Wiley, 2005.
- Le Ru, E. C.; Etchegoin, P. G. *Principles of Surface-Enhanced Raman Spectroscopy*, Elsevier, 2009.
- Poole, C. P.; Owens, F. J. *Introduction to Paramagnetic Resonance*, Wiley, 1999.
- Weil, J. A.; Bolton, J. R. *Electron Paramagnetic Resonance*, 2nd ed., Wiley, 2007.
- Gütlich, P.; Bill, E.; Trautwein, A. X. *Mössbauer Spectroscopy and Transition Metal Chemistry*, Springer, 2011.
- Atkins, P.; de Paula, J. *Physical Chemistry*, 10th ed., Oxford, 2014.
- NIST WebBook, NIST Chemistry WebBook (Raman spectra): https://webbook.nist.gov
- Greenfield, N. J. *Determination of protein secondary structure from circular dichroism*, Rev. Biophys. Chem. 5, 225–247 (2006).
- Ferrari, A. C.; Robertson, J. *Interpretation of Raman spectra of disordered and amorphous carbon*, Phys. Rev. B 61, 14095 (2000).
