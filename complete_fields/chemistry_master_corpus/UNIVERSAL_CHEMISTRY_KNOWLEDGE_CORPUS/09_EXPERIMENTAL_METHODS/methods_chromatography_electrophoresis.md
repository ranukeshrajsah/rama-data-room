---
title: "Experimental Methods Archive — Chromatography and Electrophoresis (Part 2)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_chromatography_electrophoresis.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — Chromatography and Electrophoresis (Part 2)
- Archive ID: METHOD-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: planar, column and capillary chromatography; gel and capillary
  electrophoresis
- Companion files: `methods_titration_gravimetric.md`,
  `methods_spectroscopy_sample_prep.md`, `methods_electrochem_thermal.md`,
  `methods_general_practice_qa.md`
- General rule: chromatographic methods separate by differential partitioning
  between a stationary phase and a mobile phase. Retention is quantified by
  retention factor k′ = (t_R − t_0)/t_0, resolution Rs = 2(t_R2 − t_R1)/(w1 +
  w2), and peak area/height for quantification.

<!-- APPEND -->

### METHOD-000009 — Thin-Layer Chromatography (TLC)

- **Category:** planar chromatography
- **Principle:** separation by differential migration of solutes on a coated
  planar stationary phase driven by capillary flow of a solvent front
  (eluant). Retardation factor R_f = distance travelled by spot / distance
  travelled by solvent front.
- **Reagents & samples:** TLC plates (silica gel, alumina, cellulose on
  glass/plastic/foil), eluant system (e.g., hexane/ethyl acetate mixtures),
  visualization reagents (UV lamp 254/366 nm, iodine vapour, ninhydrin for
  amines, vanillin, phosphomolybdic acid — reagent choice depends on class),
  reference standards.
- **Procedure outline:** spot sample and standards on baseline line; develop
  plate in chamber with suitable saturation; dry; visualize; compute R_f;
  compare with standards for semi-quantitative identity/purity.
- **Measurements:** R_f values; spot shape/degree of tailing; detection
  limit depends on stain sensitivity.
- **Controls:** co-spotted reference standard, solvent front control,
  plate activity/batch consistency.
- **Error analysis:** overloading causing streaking, chamber saturation
  affecting R_f, temperature/humidity drift, spot diffusion on drying.
- **Uncertainty:** semi-quantitative; R_f reproducibility ±0.02–0.05 typical
  under controlled conditions `(unverified)`.
- **Limitations:** low resolution vs column methods, destructive to sample
  when scraped for recovery, poor quantitation without densitometry.
- **Applications:** reaction monitoring, purity checks, solvent-system
  scouting for HPLC/GC, teaching, field screening.

### METHOD-000010 — Gas Chromatography (GC)

- **Category:** column chromatography (gas–liquid or gas–solid)
- **Aliases:** GC, GLC; GC–FID, GC–TCD, GC–ECD, GC–NPD
- **Principle:** volatile analytes partition between inert carrier gas
  (mobile) and stationary phase (liquid film on capillary or packed support);
  retention governed by boiling point and polarity interactions; detectors
  respond to mass flux (FID: carbon-ion flame; TCD: thermal conductivity;
  ECD: halogenated/electronegative species; NPD: N/P compounds).
- **Reagents & samples:** carrier gas (He, H₂, N₂ — purity critical), capillary
  column (e.g., 5% phenyl / 95% dimethyl polysiloxane — DB-5-type), inlet
  liner, septum, detector gases (H₂/air for FID; make-up gas for ECD),
  internal standard, reference standards, derivatization reagents when
  needed (e.g., silylation of non-volatile analytes).
- **Procedure outline:** prepare sample (dissolve in volatile solvent,
  dilute to linear range); inject split or splitless; oven temperature
  programme; carrier flow per method; integrate peaks; quantify vs
  calibration curve or internal standard.
- **Measurements:** retention time, peak area/height, resolution, peak
  asymmetry; detector response linearity; carrier linear velocity optimum
  (van Deemter).
- **Controls:** solvent blank, internal standard, daily calibration check,
  column bleed check, retention-time lock (standard mix), mass check where
  coupled to MS.
- **Error analysis:** inlet discrimination for split injection, septum leak,
  column bleed/active sites causing tailing, coelution, detector saturation,
  sample degradation in hot inlet.
- **Uncertainty:** GC–FID quantitation ~1–3 % relative routine `(unverified)`;
  improved with internal standards and matrix-matched calibration.
- **Limitations:** requires thermal volatility/derivatizability; non-volatile
  and thermally labile compounds excluded; limited identification without MS
  or standards.
- **Applications:** solvents, fuels, environmental volatiles (BTEX, VOCs),
  food flavours, pharmaceutical impurities, forensic toxicology.

### METHOD-000011 — High-Performance Liquid Chromatography (HPLC/UPLC)

- **Category:** column chromatography (liquid)
- **Aliases:** HPLC, UPLC, LC; reversed-phase LC (RPLC), normal-phase LC (NPLC),
  ion-exchange (IEX), size-exclusion (SEC)
- **Principle:** separation by differential partitioning between a pumped
  mobile phase and a stationary phase in a packed column. Retention governed
  by polarity (reversed phase: nonpolar stationary phase, polar mobile phase;
  retention via hydrophobic partitioning and secondary interactions).
- **Reagents & samples:** HPLC-grade solvents (water, acetonitrile, methanol,
  buffers), column (C18/C8 silica or polymeric), guard column, inline filter,
  autosampler vials, reference standards, mobile-phase additives (formic
  acid, TFA, ion-pair reagents — used sparingly due to MS/UV interference).
- **Procedure outline:** degas and filter mobile phase; prime column and
  detector; equilibrate; inject sample (loop or needle); run gradient or
  isocratic programme; monitor detector (UV, PDA, RI, ELSD, MS); integrate
  and quantify vs calibration curve or internal standard.
- **Measurements:** retention time, peak area/height, resolution, tailing
  factor, plate count; detector wavelength (UV typically 190–400 nm).
- **Controls:** system suitability (retention time, resolution, plate count
  per pharmacopeial criteria), blank injection, calibration standards,
  column equilibration check, carryover test.
- **Error analysis:** column contamination/fouling, void-volume
  injection error, pump pulsation, detector lamp ageing (UV), temperature
  fluctuations, gradient dwell volume mismatch between methods.
- **Uncertainty:** routine ~1–5 % relative without internal standard;
  <1 % with stable isotope-labelled or matched internal standards
  `(unverified)`.
- **Limitations:** requires UV/RI/MS-detectable or derivatisable analytes;
  complex matrices need sample prep; columns degrade and need replacement.
- **Applications:** pharmaceuticals, biopharma (proteins, peptides), food
  additives, environmental contaminants, forensic and clinical analysis.

### METHOD-000012 — Size-Exclusion Chromatography (SEC/GPC)

- **Category:** column chromatography (separation by hydrodynamic volume)
- **Aliases:** gel permeation chromatography (GPC), gel filtration (aqueous
  variant), molecular-weight distribution analysis
- **Principle:** molecules separated by size: large molecules excluded from
  pores elute first; small molecules penetrate pores and elute later.
  Retention is nearly independent of chemistry — calibrated with polymer
  standards to yield molecular weight distribution (Mn, Mw, Đ).
- **Reagents & samples:** SEC column (porous silica/polymer beads), mobile
  phase matched to sample solubility, calibration standards (narrow
  polystyrene, PEG), filters (0.2 µm), internal standard (e.g., toluene).
- **Procedure outline:** filter sample and mobile phase; equilibrate column;
  run calibration curve with standards; inject sample; integrate peak;
  compute molecular weights via calibration curve.
- **Measurements:** elution volume vs molecular weight; Mw, Mn, polydispersity
  index; peak symmetry; exclusion limit.
- **Controls:** calibration curve each batch/day, blank, replicate injections,
  system suitability (resolution between calibration peaks).
- **Error analysis:** secondary interactions (adsorption) distorting retention,
  column fouling, incorrect solvent match changing hydrodynamic volume,
  detector calibration (RI vs UV response differences).
- **Uncertainty:** ~5–10 % relative on molecular weight typical `(unverified)`;
  dispersity indices more sensitive to low-MW tail.
- **Limitations:** cannot resolve same-size different-chemistry species;
  requires soluble sample; low resolution vs other modes; RI detector
  sensitivity moderate.
- **Applications:** polymer MW distribution, protein aggregation state,
  oligosaccharide profiling, biopharma release testing.

### METHOD-000013 — Ion Chromatography (IC)

- **Category:** column chromatography (ion exchange)
- **Principle:** separation of ions by electrostatic interaction with charged
  stationary phase; eluted by competing ions in mobile phase (gradient or
  isocratic). Conductivity or suppressed-conductivity detection typical.
- **Reagents & samples:** ion-exchange column (anion or cation), eluent
  (carbonate/bicarbonate for anions; methanesulfonic acid for cations),
  suppressor, calibration standards, 0.2 µm filter, sample vials.
- **Procedure outline:** filter/dilute sample; equilibrate column and
  suppressor; inject; separate; suppress background conductivity; integrate
  conductivity peaks; quantify vs calibration.
- **Measurements:** retention time, conductivity peak area, suppression
  efficiency, background conductivity.
- **Controls:** blank, multi-level calibration, CRMs for water/soil,
  column capacity check.
- **Error analysis:** matrix overloading, coelution of matrix ions, suppressor
  exhaustion, eluent purity (trace metals/organics raise background).
- **Uncertainty:** ~1–5 % relative routine `(unverified)`.
- **Limitations:** sample must be aqueous/ionisable; organic solvents limited;
  high-salt matrices need dilution or matrix elimination.
- **Applications:** water anions/cations (F⁻, Cl⁻, NO₃⁻, SO₄²⁻, Na⁺,
  NH₄⁺), environmental monitoring, food additive anions, clinical electrolytes.

### METHOD-000014 — Affinity Chromatography

- **Category:** column chromatography (bioaffinity)
- **Principle:** highly specific binding between immobilised ligand on
  stationary phase and target biomolecule; elution by competitive ligand,
  pH shift, or chaotrope (e.g., imidazole for His-tagged proteins, low pH for
  antibodies, ATP for kinases).
- **Reagents & samples:** affinity resin (Ni-NTA, protein A/G, antigen
  column), binding buffer, elution buffer, protease inhibitors, filters,
  calibration/purification standard (e.g., known protein).
- **Procedure outline:** equilibrate column; load clarified lysate/sample;
  wash unbound; elute bound target; concentrate/dialyse; assess purity by
  SDS-PAGE/SEC/LC-MS.
- **Measurements:** binding capacity, yield, purity (SDS-PAGE densitometry or
  SEC-MALS), elution profile.
- **Controls:** positive/negative control protein, blank run, resin capacity
  check, leakage test (ligand leaching).
- **Error analysis:** non-specific adsorption, proteolysis during long runs,
  ligand leaching reducing capacity, sample aggregation on column.
- **Uncertainty:** recovery/yield quantification ~5–15 % relative typical
  for protein work `(unverified)`; purity by orthogonal methods.
- **Limitations:** requires known high-affinity ligand; scale-up can be
  expensive; only one/few targets per column; harsh elution may denature.
- **Applications:** protein purification, antibody production, enzyme
  isolation, diagnostics (immunoassay supports), bioprocessing.

### METHOD-000015 — Gel Electrophoresis (SDS-PAGE)

- **Category:** electrophoresis (gel)
- **Principle:** proteins denatured by SDS and reduced, giving uniform
  charge-to-mass ratio; migrate through polyacrylamide gel under electric
  field; separated by molecular weight (size sieving). Stain (Coomassie,
  silver) or Western blot for detection.
- **Reagents & samples:** polyacrylamide gel (cast or precast), running
  buffer (Tris-glycine or Bis-Tris), SDS sample buffer with reducing agent,
  protein ladder, stain or transfer membrane for blotting.
- **Procedure outline:** boil/denature sample in SDS buffer; load with
  ladder; run at constant voltage until dye front reaches gel bottom; stain;
  destain; image; estimate MW from ladder.
- **Measurements:** migration distance vs log MW; band intensity (semi-quant);
  gel percentage (resolution range).
- **Controls:** ladder, known protein control, blank lane, gel concentration
  check.
- **Error analysis:** smiling/band distortion from uneven field or heat,
  overloading, incomplete transfer in blotting, stain saturation.
- **Uncertainty:** MW estimation ~±5–10 % typical; semi-quantitative
  densitometry ~20 % `(unverified)`.
- **Limitations:** denaturing — loses native info; poor for very small or
  very large proteins; co-migrating bands unresolved.
- **Applications:** protein purity/identity, proteomics sample prep,
  Western blotting, quality control of biologics.

### METHOD-000016 — Capillary Electrophoresis (CE)

- **Category:** electrophoresis (capillary)
- **Aliases:** CE, CZE, CIEF, MEKC, CGE
- **Principle:** separation by differential migration of charged species
  through a narrow capillary under high electric field, driven by electro-
  osmotic flow (EOF). Resolution governed by electrophoretic mobility
  differences and injection plug size; detection by UV absorbance on-capillary
  or LIF.
- **Reagents & samples:** fused-silica capillary (e.g., 50–75 µm i.d.,
  ~30–100 cm), background electrolyte (borate, phosphate, or organic buffer),
  internal standard, sample in low-conductivity matrix.
- **Procedure outline:** condition capillary (NaOH rinse, buffer fill); inject
  by pressure or electrokinetic; apply voltage (typically 10–30 kV — safety
  interlocked); separate; detect at window near outlet; integrate peaks.
- **Measurements:** migration time, peak area, resolution, current ( Joule
  heating monitor), capillary temperature.
- **Controls:** buffer blank, standard mix for migration-time lock, capillary
  performance check (peak symmetry, current stability), conditioning cycle.
- **Error analysis:** sample matrix conductivity mismatch causing injection
  bias, capillary fouling, bubble formation, Joule heating gradients,
  adsorption to wall.
- **Uncertainty:** CE quantitation ~1–5 % with internal standard
  `(unverified)`; migration-time reproducibility requires strict conditioning.
- **Limitations:** requires charged or derivatisable analytes; neutral
  molecules need MEKC micelles; limited loading; matrix sensitivity.
- **Applications:** pharmaceutical chiral purity, inorganic anions/cations,
  DNA fragment analysis, protein charge variants, food additives.

### METHOD-000017 — Two-Dimensional Gel Electrophoresis (2D-PAGE)

- **Category:** electrophoresis (2D)
- **Principle:** first dimension separates by isoelectric point (pI) in an
  immobilised pH gradient (IEF); second dimension separates by molecular
  weight under denaturing SDS-PAGE. Produces a 2D map of protein spots.
- **Reagents & samples:** IPG strips (pH gradient), IEF buffer, SDS-PAGE gel,
  sample in IEF-compatible buffer, stain or MS-compatible stain.
- **Procedure outline:** rehydrate IPG strip; load sample; run IEF focusing;
  equilibrate strip in SDS buffer; transfer to second-dimension gel; run
  SDS-PAGE; stain; image; spot-pick for MS identification.
- **Measurements:** spot position (pI, MW), spot intensity, spot count.
- **Controls:** standard protein mix, gel-to-gel reproducibility markers,
  blank.
- **Error analysis:** focusing streaks (salt overload), spot overlap, staining
  saturation, MS sample loss during spot excision.
- **Uncertainty:** spot quantitation ~20–30 % `(unverified)`; used mainly
  for relative changes, not absolute amounts.
- **Limitations:** technically demanding; limited dynamic range; membrane
  proteins need special solubilisation.
- **Applications:** proteomics biomarker discovery, comparative proteomics,
  protein isoform mapping.

### METHOD-000018 — Electrophoretic Mobility Shift Assay (EMSA) / Gel Shift

- **Category:** electrophoresis (binding assay)
- **Principle:** protein–nucleic-acid (or protein–protein) binding changes
  electrophoretic mobility of labelled probe through native PAGE; shift
  indicates complex formation; competition/supershift identifies partners.
- **Reagents & samples:** labelled DNA/RNA probe (32P or fluorescent),
  protein extract or purified protein, binding buffer with competitors
  (poly(dI-dC), BSA), native polyacrylamide gel, autoradiography/fluorescence
  imaging.
- **Procedure outline:** bind probe + protein in buffer; load on native gel;
  run; image shift; competition controls with excess unlabelled probe or
  mutant probe.
- **Measurements:** shifted vs unshifted band intensity; binding affinity
  estimated by titration.
- **Controls:** free probe only, probe + BSA, excess competitor, mutant probe.
- **Error analysis:** non-specific binding, probe degradation, overloading.
- **Uncertainty:** semi-quantitative; KD estimates ~order-of-magnitude
  `(unverified)`.
- **Limitations:** requires soluble protein; low throughput; not real-time.
- **Applications:** transcription factor binding, RNA–protein interactions,
  protein complex assembly studies.

### METHOD-000019 — Chromatography–Mass Spectrometry Coupling (GC–MS, LC–MS)

- **Category:** hyphenated technique
- **Principle:** chromatographic separation followed by mass-spectrometric
  detection of each eluting peak; the mass spectrum provides identification
  (molecular ion, fragments) and selected reaction monitoring (SRM/MRM) or
  extracted-ion quantification.
- **Reagents & samples:** chromatograph as per METHOD-000010/000011, MS
  interface (EI, ESI, APCI), tune/calibration standard (e.g., PFTBA for EI,
  reserpine/leucine-enkephalin for ESI — compound choice per instrument),
  isotopically labelled internal standard for quantitative work.
- **Procedure outline:** tune MS; run chromatography; acquire full-scan or
  MRM chromatograms; extract ion chromatograms; integrate; match spectra to
  library or authentic standard.
- **Measurements:** retention time, m/z, peak area, ion ratios, mass accuracy,
  MS/MS transitions.
- **Controls:** tune check, blank, calibration curve, isotope-labelled IS,
  matrix-matched standards, carryover check.
- **Error analysis:** ion suppression/enhancement (ESI matrix effects),
  in-source fragmentation, carryover, mass drift, chromatographic coelution
  of isobars.
- **Uncertainty:** quantitative LC–MS/MS ~5–15 % routine without isotope IS;
  <5 % with stable-isotope-labelled IS `(unverified)`.
- **Limitations:** requires ionisable/volatile analytes; matrix effects need
  careful calibration; high instrument cost and maintenance.
- **Applications:** trace environmental contaminants, drug metabolism,
  pesticide residues, forensic toxicology, proteomics, metabolomics.






