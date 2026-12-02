---
title: "Experimental Methods Archive — Spectroscopy and Sample Preparation (Part 3)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_spectroscopy_sample_prep.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — Spectroscopy and Sample Preparation (Part 3)
- Archive ID: METHOD-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: optical, vibrational, magnetic-resonance spectroscopy methods and
  sample preparation for analysis
- Companion files: `methods_titration_gravimetric.md`,
  `methods_chromatography_electrophoresis.md`,
  `methods_electrochem_thermal.md`, `methods_general_practice_qa.md`
- Each spectroscopic method obeys a quantitative relation where applicable
  (e.g., Beer–Lambert A = εbc for UV–Vis). Typical performance figures are
  educational estimates marked `(unverified)`.

<!-- APPEND -->

### METHOD-000020 — UV–Vis Absorption Spectrophotometry

- **Category:** optical spectroscopy
- **Principes:** Beer–Lambert law A = log₁₀(I₀/I) = ε·b·c for dilute solutions;
  band assignment by electronic transition (π→π*, n→π*); wavelength range
  ~190–1100 nm (far-UV needs purge or N₂).
- **Reagents & samples:** UV-grade solvents (water, ethanol, hexane, acetonitrile
  — matched to analyte solubility), quartz or glass cuvettes (path length
  1 cm typical; 0.1–10 cm available), standards bracketing expected range,
  blank.
- **Procedure outline:** prepare blank and sample solutions at matched matrix;
  zero instrument with blank; scan or read at λ_max; record absorbance; compute
  concentration via calibration curve or ε.
- **Measurements:** absorbance vs wavelength; λ_max; ε (molar absorptivity);
  linear dynamic range (typically A 0.01–1.5).
- **Controls:** reagent blank, solvent blank, calibration curve each run,
  replicate scans, check stray-light limits at high A.
- **Error analysis:** stray light at high absorbance, solvent absorption below
  ~200 nm, temperature dependence of ε, cuvette mismatch, bubble scattering,
  over-concentrated samples outside Beer–Lambert range.
- **Uncertainty:** ~1–3 % relative for well-behaved systems `(unverified)`;
  degrades outside linear range.
- **Limitations:** requires chromophore; insensitive for weakly absorbing
  species; colourless samples need derivatisation or other method.
- **Applications:** assay of dyes, drugs, enzymes (kinetics), nucleic acids,
  metal complexes, water quality (e.g., nitrate, chlorine), teaching labs.

### METHOD-000021 — Fourier-Transform Infrared Spectroscopy (FTIR)

- **Category:** vibrational spectroscopy
- **Principle:** absorption of mid-IR radiation by molecular vibrations;
  interferometer (Michelson) modulates broadband source; Fourier transform of
  interferogram gives spectrum vs wavenumber (4000–400 cm⁻¹ typical, extends
  to far-IR ~50 cm⁻¹ with special optics). Selection rule: net dipole change.
- **Reagents & samples:** KBr pellets (for solids), Nujol/mulls (oils),
  thin films on NaCl/KBr plates, ATR crystal (diamond/ZnSe/Ge) for direct
  solid/liquid sampling, deuterated solvents for solution work.
- **Procedure outline:** prepare sample (grind with KBr, smear film, or ATR
  contact); record background; acquire interferogram; Fourier transform;
  normalise; compare to reference spectra or measure peak areas.
- **Measurements:** transmittance/absorbance vs wavenumber; peak position,
  intensity, width; functional group identification.
- **Controls:** background check, polystyrene or certified reference film
  for wavenumber calibration, replicate spectra.
- **Error analysis:** atmospheric water/CO₂ interference (purge with dry air
  or N₂), KBr moisture uptake, ATR contact-pressure variability, particle
  size effects on scattering (Christiansen effect).
- **Uncertainty:** qualitative ID highly reliable; quantitative ~5–10 %
  relative `(unverified)` without careful calibration.
- **Limitations:** water strongly absorbs (limits aqueous work), KBr hygroscopic,
  overlapping bands in mixtures, cannot detect homonuclear bonds (N₂, O₂).
- **Applications:** polymer ID, organic functional-group analysis, coating
  QC, forensic trace evidence, reaction monitoring (in situ ATR).

### METHOD-000022 — Raman Spectroscopy

- **Category:** vibrational spectroscopy
- **Principle:** inelastic scattering of monochromatic laser light; scattered
  photons shift by vibrational quanta (Stokes/anti-Stokes); selection rule:
  polarizability change — complementary to IR (Raman active ≠ IR active).
- **Reagents & samples:** minimal prep — glass vials, capillaries, powders;
  surface-enhanced Raman (SERS) substrates for trace work; water is a weak
  scatterer so aqueous samples are easy.
- **Procedure outline:** focus laser on sample; collect scattered light
  through notch/edge filter; disperse on CCD/spectrograph; acquire
  spectrum; baseline-correct; match to library or measure bands.
- **Measurements:** Raman shift (cm⁻¹), intensity; laser wavelength
  (785 nm typical for organics; 532/633 nm for resonance enhancement;
  1064 nm to avoid fluorescence).
- **Controls:** silicon wafer standard (520.7 cm⁻¹ line) for calibration,
  blank substrate, replicate spots (check heterogeneity).
- **Error analysis:** fluorescence swamping, laser heating/decomposition of
  sensitive samples, cosmic-ray spikes, cosmic ray removal artifacts,
  SERS substrate variability.
- **Uncertainty:** qualitative ID strong; quantitative requires SERS
  standardisation or careful internal standard; ~5–15 % `(unverified)`.
- **Limitations:** weak signal (low cross-section); fluorescence interference;
  sample heating at high laser power; SERS enhancement non-uniform.
- **Applications:** aqueous/biological samples, polymorph ID (pharma),
  carbon materials (graphene, CNTs), pigment/forensic ID, in-process
  monitoring.

### METHOD-000023 — Fluorescence / Photoluminescence Spectroscopy

- **Category:** optical spectroscopy (emission)
- **Principle:** absorption at excitation wavelength followed by emission at
  longer wavelength (Stokes shift); intensity ∝ absorbed photons × quantum
yield Φ; highly sensitive (single-molecule detection possible under
  optimised conditions).
- **Reagents & samples:** fluorophore-labelled or intrinsically fluorescent
  analyte, matched cuvette (quartz, low auto-fluorescence), blank, standards
  in linear range.
- **Procedure outline:** select excitation/emission wavelengths (scan for
  maxima); measure emission spectrum or intensity at fixed λ_em; build
  calibration curve; correct for inner-filter effect at high absorbance.
- **Measurements:** excitation/emission spectra, quantum yield (absolute or
  relative), lifetime (TCSPC or phase), anisotropy, intensity.
- **Controls:** Raman scatter of solvent, blank, calibration curve,
  photobleaching check (repeat scans).
- **Error analysis:** photobleaching, quenching by matrix/oxygen, inner
  filter effect, temperature sensitivity, Raman/scatter background.
- **Uncertainty:** ~1–5 % relative with care `(unverified)`; single-molecule
  work far more variable.
- **Limitations:** requires fluorophore; matrix quenching; oxygen sensitivity
  requires degassing for precise work.
- **Applications:** bioassays (ELISA, reporter genes), environmental
  monitoring (PAH detection), materials (OLED emitters), protein folding,
  forensic fingerprints, flow cytometry.

### METHOD-000024 — NMR Sample Preparation

- **Category:** sample preparation for magnetic resonance
- **Principle:** NMR requires the analyte dissolved in a deuterated solvent
  (to lock field frequency via ²H signal and suppress solvent ¹H signal);
  solvent choice depends on solubility and chemical shifts. Concentration
  ~5–50 mM typical for ¹H, lower for insensitive nuclei.
- **Reagents & samples:** deuterated solvents (CDCl₃, D₂O, DMSO-d₆, CD₃OD,
  acetone-d₆, CD₃CN), NMR tubes (5 mm standard; 3 mm for mass-limited),
  TMS or solvent residual peak as chemical-shift reference, coaxial insert
  for insoluble samples, paramagnetic relaxation agents (e.g., Cr(acac)₃)
  if needed.
- **Procedure outline:** dissolve weighed sample in deuterated solvent;
  add reference; filter if particulates; transfer to NMR tube; verify fill
  height and cap; equilibrate to probe temperature; acquire.
- **Measurements:** chemical shift (δ, ppm vs TMS), coupling constants (Hz),
  integration, line width; solvent residual peaks indicate pH/moisture.
- **Controls:** solvent blank, known standard (e.g., ethylbenzene or
  manufacturer reference), shimming check, 90° pulse calibration check.
- **Error analysis:** moisture in solvent shifting OH/NH signals, paramagnetic
  impurities broadening lines, temperature gradients, incomplete dissolution,
  tube impurities (especially with sensitive nuclei).
- **Uncertainty:** chemical shifts reproducible to ~±0.01 ppm under
  controlled conditions; quantitation via integration ~1–5 % `(unverified)`.
- **Limitations:** requires soluble, reasonably concentrated sample; large
  molecules give broad overlapped signals; paramagnetic/metal samples
  problematic; solvent choice can shift spectra (H-bonding effects).
- **Applications:** structure elucidation, purity assay, kinetics, metabolomics,
  quality control of organics.

### METHOD-000025 — Atomic Spectroscopy Sample Digestion (AA/ICP)

- **Category:** sample preparation for atomic spectroscopy
- **Principle:** convert solid/liquid sample to clear solution of free
  atoms/ions for AAS, AES, or ICP-MS/OES analysis. Digestion breaks matrix
  bonds and dissolves analyte; nebulisation converts solution to aerosol for
  atomisation/excitation/ionisation.
- **Reagents & samples:** acids (HNO₃ preferred oxidising acid, HCl, HF for
  silicates — HF requires specialised handling), microwave digestion
  vessels, hot-block or open digestion, matrix modifiers, calibration
  standards in matched acid matrix.
- **Procedure outline:** weigh sample; add acids per digestion protocol;
  digest (microwave or hot plate — under fume extraction for volatile
  acids); cool; filter/dilute to volume; analyse by instrument; quantify
  vs calibration curve.
- **Measurements:** analyte concentration (ppm/ppb) in digest; digestion
  recovery via spike; blank.
- **Controls:** method blank, spike recovery (typically 80–120 % acceptance
  criterion — unverified), CRM, duplicate digests.
- **Error analysis:** incomplete digestion (silicates need HF), volatile
  analyte loss (Hg, As), contamination from reagents/glassware, matrix
  effects in nebuliser/ionisation, carryover.
- **Uncertainty:** total method uncertainty dominated by digestion recovery;
  ~5–15 % typical for complex matrices `(unverified)`.
- **Limitations:** destructive; matrix-dependent recovery; HF digestion
  requires plasticware and specialised safety; some elements lost as
  volatile halides.
- **Applications:** soil/water metal analysis, food metal content, pharma
  elemental impurities (ICH Q3D), clinical trace elements, environmental
  monitoring.

### METHOD-000026 — General Sample Preparation (Homogenisation, Drying, Grinding)

- **Category:** foundational sample handling
- **Principle:** analytical results depend on sample representativeness;
  subsampling, homogenisation, drying, and grinding reduce heterogeneity
  and standardise moisture state. Incremental sampling theory underlies
  correct subsampling for heterogeneous materials.
- **Reagents & samples:** sample containers (amber glass, HDPE), desiccators
  or ovens for drying, mortars/grinders (agate, zirconia, tungsten carbide
  for contamination-sensitive work), sieves for size fractionation.
- **Procedure outline:** identify sampling plan and increment mass; homogenise
  by quartering or mechanical mixing; dry at defined temperature if method
  specifies; grind to required fineness; store in clean container; subsample
  for analysis.
- **Measurements:** moisture content (loss-on-drying), particle size
  distribution, sample mass, storage stability.
- **Controls:** sampling blanks, duplicate subsamples, blank containers,
  CRM for method check.
- **Error analysis:** sampling error (dominant for heterogeneous materials),
  contamination during grinding (steel mortars add Fe/Cr), moisture
  re-absorption, segregation during transport.
- **Uncertainty:** sampling uncertainty often exceeds analytical
  uncertainty for heterogeneous samples; document sampling protocol.
- **Limitations:** cannot compensate for unrepresentative original sampling;
  grinding can cause analyte loss (volatiles) or alteration (heat-sensitive).
- **Applications:** all analytical chemistry; food/soil/pharma sampling;
  forensic chain of custody; environmental monitoring networks.

### METHOD-000027 — Microanalysis (CHN/O/X/S) and Elemental Analysis

- **Category:** elemental analysis
- **Principle:** combustion or pyrolysis of sample converts C/H/N/O/S/halides
  to measurable gases (CO₂, H₂O, N₂, SO₂); detectors (thermal conductivity,
  IR, chemiluminescence) quantify each element; results give empirical
  formula.
- **Reagents & samples:** vanadium pentoxide or tin capsules for combustion
  aid, helium carrier gas, calibration acetanilide or sulfanilamide
  standards, sample ~1–2 mg (CHN) or ~10 mg (O/S by pyrolysis).
- **Procedure outline:** weigh sample into capsule; combust at high
temperature in oxygen/helium; sweep gases through detectors; integrate;
compute %C/%H/%N/%S/%O.
- **Measurements:** elemental mass fractions; empirical formula; combustion
  temperature profile.
- **Controls:** acetanilide calibration, blank capsule, replicate runs.
- **Error analysis:** incomplete combustion (needs catalyst/aid), moisture
  interference for H, N determination interference from N-containing
  combustion aids, sample heterogeneity at mg scale.
- **Uncertainty:** ~0.3–1 % absolute per element typical `(unverified)`;
  O by difference carries larger uncertainty.
- **Limitations:** destructive; requires homogeneous sample at mg scale;
  some elements (F, Cl, metals) need separate methods; cannot distinguish
  isotopes.
- **Applications:** empirical formula determination, purity check,
  pharmaceutical QC, polymer analysis, forensic identification.
