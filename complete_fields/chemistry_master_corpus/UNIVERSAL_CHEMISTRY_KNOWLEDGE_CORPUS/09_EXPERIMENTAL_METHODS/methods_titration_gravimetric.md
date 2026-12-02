---
title: "Experimental Methods Archive — Titration and Gravimetric Analysis (Part 1)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_titration_gravimetric.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — Titration and Gravimetric Analysis (Part 1)
- Archive ID: METHOD- (experimental methods)
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: volumetric (titration) analysis and gravimetric analysis
- Companion files: `methods_chromatography_electrophoresis.md`,
  `methods_spectroscopy_sample_prep.md`, `methods_electrochem_thermal.md`,
  `methods_general_practice_qa.md`






## METHOD RECORD FORMAT
Each record carries: principle, reagents & samples, procedure outline
(educational level only — no hazardous operational detail), measurements,
controls, error analysis, uncertainty, limitations, applications.
Quantitative statements follow IUPAC analytical chemistry conventions;
method-specific performance figures are typical educational estimates and are
marked `(unverified)` where they depend on apparatus quality.

<!-- APPEND -->

### METHOD-000001 — Acid–Base Titration (Volumetric)

- **Category:** titration (volumetric analysis)
- **Aliases:** volumetric titration; neutralisation titration; strong/weak acid–base titration; aqueous and non-aqueous variants
- **Principle:** a stoichiometric reaction between analyte and titrant with an
  equivalence point located by an indicator, a pH electrode, or a spectroscopic
  probe. For a monoprotic strong acid titrated with strong base:
  `V_eq = (C_analyte · V_analyte · v) / C_titrant`, where `v` is the volume
  stoichiometry (1:1 here). Weak-acid/weak-base titrations shift the equivalence
  point pH according to Ka and concentration.
- **Reagents & samples:** standardised titrant (e.g., NaOH, HCl, KHP primary
  standard for base standardisation), indicator (phenolphthalein,
  methyl orange, bromothymol blue) or pH meter, analyte in aqueous or suitable
  solvent, distilled/deionised water, conical flask, burette.
- **Procedure outline:** rinse and fill burette with titrant; pipette a
  measured aliquot of analyte into an Erlenmeyer flask; add indicator (a few
  drops) or immerse pH probe; titrate with continuous swirling until the first
  permanent colour change or until the titration curve inflection is reached;
  record final burette reading; repeat to concordance; back-titrate for
  volatile or weakly reacting analytes.
- **Measurements:** titrant volume at endpoint (burette, ±0.05 mL typical);
  titrant concentration (standardised, usually to ±0.1 % relative); indicator
  transition pH range; pH–volume curve when instrumental endpoint is used.
- **Controls:** reagent blank, standard reference material (CRM) titration,
  replicate determinations (≥3), standardisation of titrant against primary
  standard before use, indicator blank where colour masks endpoint.
- **Error analysis:** systematic — indicator endpoint offset from true
  equivalence pH (largest for weak acid/weak base pairs), CO₂ absorption by
  NaOH, burette calibration, temperature; random — reading, endpoint judgement
  (subjective, ~1–2 drops), sample heterogeneity.
- **Uncertainty:** combined standard uncertainty typically dominated by titrant
  standardisation and endpoint detection; educational target ≤0.3–0.5 % relative
  for good technique `(unverified)`.
- **Limitations:** requires a quantitative, reasonably fast acid–base reaction
  with a detectable endpoint; unsuitable for very weak/very dilute pairs
  without instrumental endpoint; non-aqueous media needed for many organic
  bases/acids (e.g., perchloric acid in glacial acetic acid).
- **Applications:** assay of acids/bases in pharma, food, environmental water,
  quality control of reagents, student quantitative analysis training.

### METHOD-000002 — Redox Titration

- **Category:** titration (redox)
- **Aliases:** oxidimetry; permanganometry; iodometry; dichrometry; cerimetry
- **Principle:** electron transfer between oxidant and reductant until
  equivalence; endpoint detected by indicator (self-indicating MnO₄⁻,
  starch–iodine), potentiometric jump, or biamperometric signal. Balance
  half-reactions and use electron stoichiometry, e.g.,
  MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O (acidic medium).
- **Reagents & samples:** oxidising titrants (KMnO₄, K₂Cr₂O₇, Ce⁴⁺ (cerimetry),
  I₂/I₃⁻), reducing titrants (Fe²⁺/Mohr's salt, thiosulfate for iodometry,
  As(III) for cerimetry), supporting electrolyte, acid medium (H₂SO₄ preferred;
  avoid HCl with MnO₄⁻/Cr₂O₇²⁻), starch indicator for iodometric methods.
- **Procedure outline:** standardise titrant against primary standard (oxalic
  acid or ferrous ammonium sulfate); prepare analyte solution in correct acid
  medium; titrate while swirling until endpoint persists (self-indicator) or
  until potentiometric inflection; for iodometry, add excess oxidant to release
  I₂, then titrate liberated iodine with thiosulfate using starch near endpoint.
- **Measurements:** titrant volume; reaction stoichiometry (electrons per
  molecule); temperature (slow reactions need warming); pH of medium.
- **Controls:** blank, CRM, replicate runs, check for side reactions (e.g.,
  MnO₄⁻ oxidising chloride — use H₂SO₄ medium, keep cold).
- **Error analysis:** incomplete reaction (kinetic, needs warming/induction
  period for permanganate), atmospheric oxidation/reduction of analyte or
  titrant, indicator blank, side reactions, light sensitivity of iodine
  solutions (work in dim light/amber glassware).
- **Uncertainty:** typically 0.2–1 % relative depending on system `(unverified)`;
  permanganate self-indication gives slightly earlier endpoint than true
  equivalence (excess MnO₄⁻ colour persistence).
- **Limitations:** requires sufficiently fast reversible redox couple; many
  systems need catalysis or elevated temperature; air sensitivity of Fe²⁺,
  iodide, thiosulfate; coloured/impure samples interfere with visual endpoint.
- **Applications:** iron assay (permanganometry), vitamin C (iodometric/
  dichromate), dissolved oxygen (Winkler/iodometric), pharmaceutical
  antioxidants, ore and metallurgy assay.

### METHOD-000003 — Complexometric Titration (EDTA)

- **Category:** titration (complexometric)
- **Aliases:** EDTA titration; chelatometry; metal-ion assay; water hardness
- **Principle:** formation of a stable 1:1 (or defined) metal–ligand complex at
  equivalence. EDTA⁴⁻ complexation: `Mⁿ⁺ + Y⁴⁻ → MYⁿ⁻⁴`; endpoint detected by
  metallochromic indicator (Eriochrome Black T for Ca²⁺/Mg²⁺,
  murexide for Cu²⁺/Ca²⁺ at high pH, xylenol orange for many metals) or
  potentiometry.
- **Reagents & samples:** disodium EDTA titrant (standardised vs. CaCO₃ or
  ZnSO₄ primary standard), pH buffers (ammonia/ammonium chloride for hard water;
  acetate buffer ~pH 5 for Al³⁺/Fe³⁺/Cu²⁺ with xylenol orange), masking agents
  (e.g., triethanolamine for Fe³⁺/Al³⁺, potassium cyanide — hazardous, handled
  only under controlled conditions), indicator, analyte solution.
- **Procedure outline:** dissolve sample; adjust pH to the indicator's optimum
  (a few drops of buffer per 100 mL typical); add masking agent if required;
  add indicator and titrate with EDTA until colour change stabilises; average
  concordant titres.
- **Measurements:** EDTA volume and standardised molarity; pH; masking
  efficiency; blank indicator transition.
- **Controls:** blank, CRM (e.g., certified Ca/Mg water standards),
  standardisation against CaCO₃, interferences test.
- **Error analysis:** pH deviation changing complexation constant and
  indicator behaviour; incomplete masking of interfering metals; indicator
  endpoint not matching true equivalence for some metals (secondary reactions
  of indicator); CO₃²⁻ precipitation at high pH; slow complexation kinetics for
  some metals (requires warming).
- **Uncertainty:** ~0.2–0.5 % relative typical `(unverified)`; dominated by
  standardisation and endpoint judgement.
- **Limitations:** metal must complex EDTA quantitatively at achievable pH;
  strong chelators in sample (organic ligands) can compete; selectivity
  requires masking/pH control; does not distinguish oxidation states.
- **Applications:** water hardness (Ca²⁺/Mg²⁺), pharmaceutical metal assays
  (e.g., Al, Ca salts), plating-bath analysis, ore/metal finishing, serum Ca²⁺.

### METHOD-000004 — Precipitation Gravimetric Analysis

- **Category:** gravimetry
- **Aliases:** gravimetric assay; precipitation method; weighing method
- **Principle:** quantitative precipitation of a sparingly soluble salt, then
gravimetric weighing of the dried (or ignited) residue; analyte mass inferred
from the residue's stoichiometry and the factor `F = M_analyte_equiv / M_residue`
(e.g., Cl⁻ as AgCl: F = 35.45/143.32 ≈ 0.2474).
- **Reagents & samples:** precipitant (AgNO₃ for Cl⁻/Br⁻, BaCl₂ for SO₄²⁻,
  oxalate for Ca²⁺, 8-hydroxyquinoline for Al³⁺/Mg²⁺), digestion/reprecipitation
  aids, wash solutions, filter medium (ashless quantitative paper or membrane),
  desiccator or muffle furnace.
- **Procedure outline:** dissolve sample; add precipitant slowly with stirring
to keep supersaturation low; digest (warm, stand) to coarsen precipitate;
filter through tared medium; wash with cold precipitant-containing wash
solution; dry or ignite to constant mass; weigh; compute factor.
- **Measurements:** mass of dried residue (analytical balance, ±0.0001 g
typical readability); stoichiometry of precipitate; drying temperature (105 °C
vs. ignition ~800 °C for AgCl→Ag).
- **Controls:** reagent blank, replicate precipitations, recovery check,
  CRM; check filter medium ash contribution (tare).
- **Error analysis:** coprecipitation/occlusion of interfering ions, colloid
  formation and filter loss, incomplete washing (residual precipitant),
  thermal decomposition/oxidation on ignition (e.g., BaSO₄ is stable; AgCl must
  be weighed as AgCl or reduced under controlled conditions), balance drift,
  hygroscopic residue error if not dried fully.
- **Uncertainty:** among the most accurate classical methods; ~0.1–0.3 %
  relative achievable `(unverified)` with good technique.
- **Limitations:** slow (hours), needs large sample if analyte scarce, must
  identify/selective precipitate, matrix must be digested first for many real
  samples, coprecipitation limits selectivity.
- **Applications:** chloride assay (AgCl), sulfate (BaSO₄), calcium (CaC₂O₄·H₂O),
  aluminium (8-hydroxyquinolate), nickel/dimethylglyoxime, pharmaceutical
  mineral content.

### METHOD-000005 — Volatilisation Gravimetry

- **Category:** gravimetry
- **Aliases:** loss-on-ignition; moisture/sulphate volatilisation; thermogravimetric-style weighing
- **Principle:** mass loss (or gain) on heating/drying is measured and
  attributed to a volatile component: `mass fraction = Δm / m_sample`.
  Examples: moisture by drying at 105 °C; loss-on-ignition of carbonates,
  hydrates, organic matter; water of crystallisation; SO₃ in cement.
- **Reagents & samples:** sample in pre-tared crucible, oven or muffle furnace,
  desiccator for cooling, balance.
- **Procedure outline:** weigh sample in tared crucible; dry at specified
temperature/time (e.g., 105 °C to constant mass for moisture); cool in
desiccator; reweigh; for ignition, heat in muffle furnace at prescribed
temperature (often 600–1000 °C depending on analyte — cite method SOP);
record mass loss.
- **Measurements:** mass before/after; temperature profile; time to constant
  mass.
- **Controls:** blank crucible, CRM with known volatile content, replicate
  samples, desiccator conditioning.
- **Error analysis:** incomplete drying/ignition, overheating causing
  decomposition of residue analyte, hygroscopic sample re-absorbing moisture
during weighing, buoyancy/air-density effects, crucible contamination.
- **Uncertainty:** ~0.2–1 % of measured loss typical; relative uncertainty
  grows for small volatile fractions `(unverified)`.
- **Limitations:** attributes all mass loss to one cause — ambiguous when
  multiple volatiles; destructive; not compound-specific; slow.
- **Applications:** moisture in foods/pharma (loss-on-drying), cement
  loss-on-ignition (ASTM C114 type method — standard number unverified here),
  soil organic matter (LOI), hydrate water content, assay of carbonates by
  CO₂ loss.

### METHOD-000006 — Coulometric Titration (Absolute Coulometry)

- **Category:** electrochemical / titration
- **Aliases:** coulometric titration; electrogenerated titrant; absolute
  coulometry
- **Principle:** titrant generated in situ by electrolysis of a precursor;
  endpoint detected potentiometrically or biamperometrically. The amount is
  absolute: `n = Q / (z·F)`, `Q = I·t` (Q in coulombs, F = 96485.33212 C/mol
  exact). For electrogenerated I₂ from I⁻, or Ce⁴⁺ from Ce³⁺, or OH⁻ from water.
- **Reagents & samples:** electrolyte (e.g., KI for I₂ generation, Ce(III)
  salt, sodium acetate for OH⁻), generator electrode, indicator or sensor
  electrode, analyte in suitable medium.
- **Procedure outline:** prepare supporting electrolyte containing analyte and
  precursor; set generator current (constant-current coulometry); electrolyse
  until endpoint (endpoint = equivalence, excess titrant signal); integrate
  charge over time automatically; compute moles from Q/zF.
- **Measurements:** charge Q (integrator, coulombs), generator current (mA),
  time to endpoint, temperature.
- **Controls:** blank, background current correction, generator efficiency
  check (coulometric efficiency near 100 % when designed properly —
  unverified per installation), CRM.
- **Error analysis:** side reactions at generator electrode reducing
  efficiency, current drift, incomplete mixing of generated titrant, stray
  currents, endpoint detector drift.
- **Uncertainty:** among the most accurate titrimetric methods because titrant
  amount is measured absolutely; ~0.01–0.1 % achievable `(unverified)`.
- **Limitations:** analyte must be amenable to a cleanly generated titrant;
  some systems have memory effects; requires dedicated instrument; slower per
  sample than burette methods for large samples.
- **Applications:** Karl Fischer water determination (electrogenerated I₂),
  assay of oxidisable/reducible species, organic functional group analysis,
  high-accuracy assay where burette error dominates.

### METHOD-000007 — Karl Fischer Titration (Coulometric/Volumetric)

- **Category:** titration (specialised)
- **Aliases:** KF titration; water determination; Karl Fischer method
- **Principle:** stoichiometric reaction of water with iodine in presence of
  sulfur dioxide, a base, and methanol (or modern methanol-free reagents):
  `I₂ + SO₂ + 2H₂O + ... → 2HI + H₂SO₄` (net: one I₂ per H₂O in the classic
  stoichiometry; modern reagents adjust the formulation — exact stoichiometry
  per reagent datasheet). Coulometric mode generates I₂ at the anode and is
  preferred for trace water (µg–mg levels).
- **Reagents & samples:** KF reagent (iodine + SO₂ + base + alcohol or
  alternative solvent), standardised water-in-methanol for volumetric mode or
  certified water standards, dry solvent for dilution (e.g., dry methanol or
  commercial KF solvent).
- **Procedure outline:** condition/drift the titrator until stable; inject or
  add weighed sample (or dissolve in KF solvent); titrate to endpoint; the
  instrument reports water mass from charge (coulometric) or titre
  (volumetric).
- **Measurements:** water content (ppm or mg/g); drift rate before injection;
  injection volume/mass.
- **Controls:** drift check, water standard recovery, blank solvent
  determination, replicate injections; avoid atmospheric moisture ingress.
- **Error analysis:** incomplete extraction of water from solid matrix,
  side reactions with oxidisable/reducible compounds (some KF formulations
  specify reactive-group interferences), atmospheric humidity, reagent ageing.
- **Uncertainty:** coulometric mode trace-level detection down to ~10 µg water
  typical `(unverified)`; volumetric mode for larger water contents.
- **Limitations:** measures total reactive water, not "free vs. bound" unless
  extraction conditions define it; interfering redox-active samples require
  modified reagents or workarounds.
- **Applications:** moisture in solvents, oils, polymers, pharma excipients,
  food products; QC release testing; petroleum product water spec.

### METHOD-000008 — Precipitation Titration (Argentometric)

- **Category:** titration (precipitation)
- **Aliases:** Mohr, Volhard, Fajans methods; chloride assay by AgNO₃
- **Principle:** formation of insoluble silver salt; endpoint by chromate
  indicator (Mohr: excess Ag⁺ gives red Ag₂CrO₄), back-titration of excess
  Ag⁺ with thiocyanate using Fe³⁺ indicator (Volhard), or adsorption indicator
  (Fajans: fluorescein/dichlorofluorescein). For Mohr: 2Ag⁺ + CrO₄²⁻ → Ag₂CrO₄(s)
  coloured endpoint.
- **Reagents & samples:** AgNO₃ titrant (standardised vs NaCl or KCl primary
  standard), K₂CrO₄ indicator (Mohr), Fe(NH₄)(SO₄)₂ indicator (Volhard),
  thiocyanate back-titrant, adsorption indicator (Fajans), acidified sample for
  Volhard.
- **Procedure outline:** Mohr — neutral sample + K₂CrO₄, titrate with AgNO₃
  until first permanent reddish-brown; Volhard — add excess AgNO₃ to
  acidified chloride sample, filter AgCl, back-titrate filtrate excess Ag⁺ with
  SCN⁻; Fajans — adsorption indicator, titrate in near-neutral medium.
- **Measurements:** AgNO₃ or SCN⁻ volume; indicator colour; pH (Mohr needs
  ~7–10).
- **Controls:** blank, CRM, standardisation, check for interfering anions
  (phosphate, arsenate precipitate with Ag⁺).
- **Error analysis:** early/late endpoint from indicator solubility product
  differences, pH drift, light sensitivity of Ag salts (wrap flask), coprecipitation,
  incomplete filtering of AgCl in Volhard causing low results.
- **Uncertainty:** ~0.2–0.5 % relative typical `(unverified)`; Volhard slightly
  better precision, more steps.
- **Limitations:** pH window constraints; interfering anions; coloured samples
  hamper visual endpoint; each method suited to a chloride concentration range.
- **Applications:** chloride in water/food/pharma, halide mixture analysis,
  standardisation of NaCl solutions, educational quantitative analysis.
