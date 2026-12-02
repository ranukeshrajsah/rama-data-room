---
title: "Experimental Methods Archive — Advanced Sample Preparation, Chromatography, Derivatisation, Immunoassays, and Bioimaging (Part 4)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_advanced.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — Advanced Sample Preparation, Chromatography, Derivatisation, Immunoassays, and Bioimaging (Part 4)
- Archive ID: METHOD-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: advanced extraction, injection, multidimensional chromatography,
  derivatisation, immunoassay, point-of-care sensing, flow cytometry, and
  advanced microscopy / mass-spectrometry-imaging methods not covered in
  Parts 1–3
- Companion files: `methods_titration_gravimetric.md`,
  `methods_chromatography_electrophoresis.md`,
  `methods_electrochem_thermal.md`, `methods_spectroscopy_sample_prep.md`,
  `methods_general_practice_qa.md`
- Typical performance figures are educational estimates marked `(unverified)`.

<!-- APPEND -->

### METHOD-000074 — Solid-Phase Extraction (SPE)

- **Category:** sample preparation / extraction
- **Principle:** analytes partition between a liquid sample and a solid
  sorbent (silica-based C18/C8, polymeric, ion-exchange, or mixed-mode
  cartridges) packed in a small bed; matrix components are washed away while
  the analyte is retained then eluted with a stronger solvent.
- **Reagents & samples:** SPE cartridge (typically 50–500 mg sorbent, 1–6 mL
  volume), conditioning solvent (methanol, acetonitrile), equilibration
  solvent (water or buffer), wash solvent, elution solvent, collection vials,
  vacuum or positive-pressure manifold.
- **Procedure outline:** condition cartridge; equilibrate; load sample at
  controlled flow rate (typically 1–5 mL/min); wash to remove interferences;
  elute analyte; optionally evaporate and reconstitute; analyse by GC/LC.
- **Measurements:** recovery of analyte (compare pre/post extraction),
  breakthrough check (load second aliquot), matrix effect, final
  concentration.
- **Controls:** procedural blank, matrix-matched spike, surrogate/IS,
  replicate extractions, cartridge lot check.
- **Error analysis:** breakthrough from overload or wrong pH, cartridge
  drying during load, co-extraction of lipids/humics (needs further clean-up),
  incomplete elution, batch-to-batch sorbent variability.
- **Uncertainty:** recovery typically 80–110 % `(unverified)`; uncertainty
  dominated by matrix effects downstream.
- **Limitations:** limited sample volume per cartridge; some very polar or
  very nonpolar analytes poorly retained; disposable cartridges add cost and
  waste.
- **Applications:** water, soil, food, biological sample clean-up before
  chromatography; regulatory residue methods.

### METHOD-000075 — QuEChERS

- **Category:** sample preparation / extraction (pesticide residues)
- **Principle:** quick, easy, cheap, effective, rugged, and safe extraction:
  sample is extracted with acetonitrile containing salts (buffering agents and
  drying salts such as MgSO₄/NaCl), then partitioned by adding salts that
  induce phase separation; dispersive solid-phase extraction clean-up with
  PSA (primary-secondary amine), C18, or GCB removes co-extractives.
- **Reagents & samples:** acetonitrile, extraction salts (e.g., anhydrous
  MgSO₄ + NaCl or citrate buffer system per AOAC/EN version), dispersive
  sorbents (PSA, C18, GCB), water, internal standard, centrifuge tubes.
- **Procedure outline:** weigh sample into tube, add water and acetonitrile;
  shake/vortex; add salts; shake; centrifuge; transfer acetonitrile layer;
  add dSPE sorbents; centrifuge; dilute or inject supernatant into GC-MS/MS
  or LC-MS/MS.
- **Measurements:** analyte recovery, matrix effect (post-extraction spike),
  LOQ vs MRL requirements, ion ratios for confirmation.
- **Controls:** method blank, matrix-matched calibration, procedural blank,
  replicate extractions, reference material where available.
- **Error analysis:** emulsion/phase separation failure, water content of
  sample altering recovery, PSA removing acidic analytes if over-added,
  GCB removing planar pesticides (e.g., some chlorinated aromatics).
- **Uncertainty:** method designed for high-throughput residue screening;
  recoveries typically 70–120 % `(unverified)`.
- **Limitations:** mainly validated for pesticides/veterinary residues in
  produce; less suited to very polar analytes without modification; requires
  MS/MS confirmation.
- **Applications:** pesticide and veterinary residue analysis in food,
  environmental monitoring, high-throughput screening.

### METHOD-000076 — Dispersive Liquid–Liquid Microextraction (DLLME)
- **Category:** sample preparation / microextraction
- **Principle:** a water-immiscible extraction solvent (and optionally a
  disperser solvent miscible in both phases) is injected into the aqueous
  sample; a cloudy dispersion forms with huge interfacial area; analytes
  partition into the droplets; centrifugation or magnetic separation collects
  the enriched phase for direct injection.
- **Reagents & samples:** extraction solvent (chloroform, carbon
tetrachloride, 1-undecanol — chosen for density/denser-than-water or
  lighter-than-water variants), disperser solvent (acetone, acetonitrile,
  methanol), syringe, centrifuge, GC vials.
- **Procedure outline:** inject solvent mixture into sample; vortex or
  sonicate to form dispersion; centrifuge to coalesce droplets; collect
  settled phase; inject into GC.
- **Measurements:** enrichment factor, recovery, detection limit
  improvement vs direct injection.
- **Controls:** blanks, replicate extractions, comparison to SPE/LLME
  reference.
- **Error analysis:** incomplete dispersion, solvent miscibility changes at
  high ionic strength or temperature, droplet loss during transfer,
  evaporation of volatile extraction solvents.
- **Uncertainty:** typically 80–110 % recovery `(unverified)`; small absolute
  volumes amplify transfer errors.
- **Limitations:** chlorinated solvents increasingly restricted; manual
  technique with modest throughput; mainly GC-compatible solvents.
- **Applications:** trace analysis of pesticides, drugs, pollutants in water
  and food extracts; teaching of microextraction principles.

### METHOD-000077 — Microwave-Assisted Extraction (MAE)

- **Category:** sample preparation / extraction
- **Principle:** microwave radiation (typically 2.45 GHz) heats polar solvent
  and matrix rapidly and volumetrically, raising temperature and pressure;
  enhances mass transfer and extraction kinetics compared with conventional
  heating; closed vessels allow superheated solvents above atmospheric
  boiling point.
- **Reagents & samples:** microwave digestion/extraction system with
  temperature/pressure control, Teflon vessels, extraction solvent (water,
  acid mixtures, organic solvents depending on matrix), filtered extracts.
- **Procedure outline:** weigh sample into vessel, add solvent, seal;
  program temperature ramp and hold time; cool; filter or centrifuge;
  dilute to volume; analyse.
- **Measurements:** extraction efficiency vs time/temperature, recovery of
  certified reference material, element concentrations (ICP) or organic
  analytes (chromatography).
- **Controls:** certified reference material (e.g., sediment, soil), blank,
  replicate extractions, spike recovery.
- **Error analysis:** vessel overpressure/rupture risk if overloaded, hot
  spots, incomplete digestion of refractory matrices, contamination from
  vessel wear.
- **Uncertainty:** comparable to conventional digestion when optimised;
  typically ±5–10 % for metals `(unverified)`.
- **Limitations:** closed-vessel pressure limits; organic solvents require
  specialised low-pressure systems; not all matrices microwave-absorb
  efficiently (add absorbers if needed).
- **Applications:** acid digestion for trace metals, essential-oil and
  bioactive extraction, pesticide residue extraction.

### METHOD-000078 — Supercritical Fluid Extraction (SFE)

- **Category:** sample preparation / extraction
- **Principle:** CO₂ above its critical point (T_c = 31.1 °C, p_c =
  7.38 MPa) acts as a solvent with liquid-like density and gas-like
  diffusivity; density (tuned via pressure) controls solvating power;
  modifiers (methanol, ethanol) extend polarity range; collection via
  depressurisation leaves no solvent residue.
- **Reagents & samples:** SFE system with CO₂ cylinder, modifier reservoir,
  extraction vessel (typically 5–400 mL), collection vessel/trap,
  restrictor, optional derivatisation/cleanup.
- **Procedure outline:** load sample (often with drying agent or on inert
  matrix); set temperature/pressure/density and modifier %; static then
dynamic extraction; depressurise into collection solvent or trap; analyse.
- **Measurements:** extraction yield vs density/modifier/time; analyte
  concentration; residual solvent check (should be none).
- **Controls:** replicate extractions, spike recovery, comparison to Soxhlet
  or ASE reference.
- **Error analysis:** channeling in packed bed, restrictor clogging by
  particulates, modifier percentage drift, collection losses in
  depressurisation (especially volatiles).
- **Uncertainty:** yields highly reproducible once optimised; typically
  ±2–5 % `(unverified)`.
- **Limitations:** poor for very polar analytes without modifiers; high
  capital cost; CO₂ supply logistics; scale-up non-trivial.
- **Applications:** decaffeination, essential oils, pesticide/fatty-acid
  extraction, polymer additives, environmental solids; 'green chemistry'
  solvent alternative.

### METHOD-000079 — Accelerated Solvent Extraction / Pressurised Liquid
Extraction (ASE / PLE / PFE)

- **Category:** sample preparation / extraction
- **Principle:** solvent is heated above its atmospheric boiling point under
  pressure (typically 40–200 °C, 5–20 MPa) in a sealed cell; elevated
  temperature and pressure keep solvent liquid and improve analyte
desorption/diffusion; automated sequential cells give high throughput.
- **Reagents & samples:** ASE system, extraction cells (11–100 mL), solvent
  (methanol, acetonitrile, dichloromethane, water, acid mixtures),
  collection vials, 0.45 µm filters.
- **Procedure outline:** load cell with sample (mixed with inert matrix if
  needed); program temperature, pressure, static time, cycles, flush;
  collect extract; dilute; analyse.
- **Measurements:** recovery vs temperature/time/cycle number; matrix
  effect; comparison to Soxhlet or sonication reference.
- **Controls:** certified reference material, blank, spike recovery,
  replicate cells.
- **Error analysis:** cell overpressure if solvent volume wrong, frit
  clogging by fines, extraction of co-extractives needing clean-up,
  solvent carryover between cells.
- **Uncertainty:** comparable to reference methods; typically ±5–10 %
  `(unverified)`.
- **Limitations:** requires dedicated instrument; high-pressure safety
  interlocks; not suitable for samples that decompose at elevated
  temperature.
- **Applications:** environmental solids (PAHs, PCBs, pesticides), food
  residues, polymer additives, bioactives.

### METHOD-000080 — Solid-Phase Microextraction (SPME)

- **Category:** sample preparation / microextraction (solvent-free)
- **Principle:** a coated fused-silica fibre (or other sorbent-coated
  support) is exposed to the sample headspace or immersed in liquid;
  analytes partition/adsorb onto the coating; the fibre is then injected
  directly into a GC (or desorbed for LC) injector for thermal or solvent
  desorption — no solvent used.
- **Reagents & samples:** SPME fibre assembly (coatings: polydimethyl-
  siloxane (PDMS), polyacrylate, CAR/PDMS, DVB/CAR/PDMS for volatiles;
  ionic liquids and nanomaterials for specialised work), agitation/stirring,
  headspace vials, GC inlet.
- **Procedure outline:** condition fibre; expose to equilibrated sample
  (headspace or direct immersion) for defined time with agitation;
  insert into heated GC inlet (or desorb in solvent for LC); analyse.
- **Measurements:** extracted amount ∝ K_fs·V_s·C_0 (linear up to fibre
  saturation); detection limits improved by preconcentration factor.
- **Controls:** fibre blanks, replicate fibres, internal standard, fibre
  lot and age tracking (fibres degrade).
- **Error analysis:** fibre coating wear, carryover between samples,
  matrix-dependent extraction efficiency, temperature drift during
  equilibration, competitive adsorption.
- **Uncertainty:** typically ±10–20 % without isotope standards
  `(unverified)`; absolute quantitation needs matrix-matched standards.
- **Limitations:** semi-quantitative without careful calibration; coating
  selectivity limits analyte range; fibre fragility; competitive with
  headspace for volatiles.
- **Applications:** volatile/semi-volatile organics in water, food,
  forensic, environmental; pesticides; flavours; 'green' solvent-free prep.

### METHOD-000081 — Stir-Bar Sorptive Extraction (SBSE)

- **Category:** sample preparation / microextraction
- **Principle:** a magnetic stir bar coated with polydimethylsiloxane (PDMS,
  typically 0.5–1.5 mL coating volume — ~250–1500× larger than SPME fibre)
  sorbs analytes while stirred in the sample; after extraction the bar is
  dried and thermally desorbed in a GC inlet or solvent-desorbed for LC.
- **Reagents & samples:** Twister-type stir bars, PDMS-coated bars, sample
  vials, desorption unit or GC inlet, optional solvent desorption vials.
- **Procedure outline:** add stir bar to sample, stir for defined time;
  remove, rinse/dry briefly; thermally desorb in GC (or sonicate in solvent
  for LC); analyse.
- **Measurements:** recovery, enrichment factor, LOD improvement vs
  headspace or direct injection.
- **Controls:** blanks, replicate bars, calibration in matrix, bar reuse
  limits (PDMS degrades).
- **Error analysis:** incomplete desorption, bar coating damage, carryover,
  agitation inconsistency affecting uptake kinetics.
- **Uncertainty:** typically ±10–25 % `(unverified)`; larger sorbent volume
  improves reproducibility vs SPME.
- **Limitations:** mainly GC-compatible (PDMS coating); slower than SPME
  for some matrices; bar handling manual.
- **Applications:** trace volatiles/semi-volatiles in aqueous and food
  samples, environmental analysis.

### METHOD-000082 — Headspace Analysis (Static and Dynamic)

- **Category:** sample introduction / sampling
- **Principle:** volatile analytes partition into the gas phase above a
  sample; the headspace gas is sampled (via syringe, loop, or transfer line)
  and introduced to GC. Static headspace equilibrates in a sealed vial;
  dynamic headspace (purge-and-trap) continuously strips volatiles with an
  inert gas onto a trap.
- **Reagents & samples:** headspace vials (20–100 mL) with septa/caps,
  thermostatted agitator, gas-tight syringe or autosampler, GC.
- **Procedure outline (static):** place sample + salt (to reduce solubility)
  in vial, seal, equilibrate at set temperature with agitation; withdraw
  fixed headspace volume; inject into GC. (Dynamic: see purge-and-trap,
  METHOD-000083.)
- **Measurements:** headspace concentration ∝ C_0·K·V_g/(K·V_l + V_g)
  (phase-ratio theory); response vs temperature, salt, sample volume.
- **Controls:** matrix-matched standards, blanks, replicate vials,
  equilibration time check.
- **Error analysis:** incomplete equilibration, septum leaks, sample
  foaming, temperature non-uniformity, water vapour interference.
- **Uncertainty:** typically ±5–15 % with proper control `(unverified)`.
- **Limitations:** only volatile/semi-volatile analytes; matrix effects
  significant; sensitivity lower than purge-and-trap for trace levels.
- **Applications:** residual solvents, volatiles in food/pharma/environment,
  blood alcohol, breath analysis research.

### METHOD-000083 — Purge-and-Trap

- **Category:** sample introduction / preconcentration
- **Principle:** sample is purged with inert gas (He or N₂) at elevated
  temperature; volatile analytes are swept into a trap (Tenax, silica gel,
  charcoal, or mixed sorbent) where they are retained; the trap is then
  heated and carrier gas desorbs analytes onto the GC column — combining
  extraction and injection in one step.
- **Reagents & samples:** purge-and-trap concentrator, sparging needle or
  fritted bubbler, trap(s), desorption oven, transfer line to GC, surfactant-
  free water samples typical.
- **Procedure outline:** add sample + purge gas; purge for defined time;
  dry-purge to remove water; heat trap; backflush or forward desorb to GC;
  analyse.
- **Measurements:** analyte recovery on trap, breakthrough check, LOD in
  ng/L–µg/L range `(unverified)`.
- **Controls:** trap blanks, certified water standards, surrogate standards,
  replicate purges.
- **Error analysis:** trap breakthrough for very volatile compounds, water
  carryover if dry-purge insufficient, trap contamination, sample foaming.
- **Uncertainty:** ~±10–20 % `(unverified)` for well-maintained systems.
- **Limitations:** primarily aqueous samples; volatile range limited by
  trap sorbent; maintenance-intensive (trap replacement).
- **Applications:** VOCs in drinking water, wastewater, soil extracts;
  regulated environmental monitoring.

### METHOD-000084 — Thermal Desorption

- **Category:** sample introduction / preconcentration
- **Principle:** analytes adsorbed on a sorbent tube (or SPME/stir-bar) are
  heated rapidly in an inert gas stream; desorbed vapours are either
  cryofocused onto the column head or transferred directly to GC —
  solvent-free introduction of concentrated analyte band.
- **Reagents & samples:** thermal desorption unit, sorbent tubes (Tenax,
  Carbopack, mixed beds), GC inlet or transfer line, cryogenic trap (often
  integrated).
- **Procedure outline:** load tube into desorber; purge/sample at set
  temperature; desorb at programmed temperature ramp; optionally
  cryofocus; transfer to GC; analyse.
- **Measurements:** desorption efficiency, breakthrough during sampling,
  analyte recovery vs temperature ramp.
- **Controls:** tube blanks, calibration standards on sorbent, surrogate
  compounds, replicate desorptions.
- **Error analysis:** incomplete desorption of high-boiling compounds,
  artefacts from sorbent degradation, water interference, tube overload.
- **Uncertainty:** ~±10–20 % `(unverified)`.
- **Limitations:** requires compatible GC (often split/splitless or PTV
  inlet); range limited by sorbent selectivity; high-boiling analytes need
  high desorption temperatures.
- **Applications:** air monitoring (VOCs, SVOCs), workplace exposure,
  forensic vapour analysis, SBSE/SPME introduction.

### METHOD-000085 — Large-Volume Injection (LVI)

- **Category:** sample introduction / preconcentration
- **Principle:** inject volumes far above normal (50–1000+ µL) of a
  dilute-but-clean sample to lower detection limits; solvent effect is
  managed by a large-volume injector (LVI) or PTV inlet that evaporates
  solvent while retaining analyte on a packed or coated liner.
- **Reagents & samples:** LVI/PTV inlet, large-volume syringe or autosampler
  loop, deactivated liner, weak or strong solvent matching sample matrix.
- **Procedure outline:** prepare sample in weak solvent; inject large volume
  slowly; solvent evaporates through vent or is retained while analytes
  focus at column head; analyse normally.
- **Measurements:** response vs injection volume (linearity), solvent
  venting efficiency, detection limit improvement.
- **Controls:** blanks, matrix-matched standards, venting efficiency check.
- **Error analysis:** backflash (solvent vapour into carrier gas reaching
  detector), liner discrimination for early eluters, vent timing drift.
- **Uncertainty:** comparable to conventional injection once optimised;
  ±5–15 % `(unverified)`.
- **Limitations:** requires clean samples (no non-volatiles); solvent
  choice critical; not compatible with all detectors (some suffer solvent
  load).
- **Applications:** trace-level GC analysis of dilute aqueous extracts
  (e.g., after SPE), pesticide residues, environmental screening.

### METHOD-000086 — On-Column and Cold On-Column Injection

- **Category:** sample introduction (direct column injection)
- **Principle:** sample is injected directly onto the head of the
  chromatographic column (or onto a retention gap/pre-column) rather than a
  heated inlet; 'cold' on-column injection deposits liquid directly on a
  cooled column inlet to avoid discrimination of high-boiling or labile
  analytes and to eliminate inlet discrimination entirely.
- **Reagents & samples:** on-column syringe (5–10 µL, tapered metal/plastic
  needle), retention gap or guard column, column oven cooling accessory,
  deactivated precolumn.
- **Procedure outline:** cool column inlet below solvent boiling point;
  insert syringe needle into retention gap/column head; inject slowly;
  start oven program; analyse.
- **Measurements:** peak shape/width, discrimination check vs splitless
  inlet, recovery of labile/high-MW compounds.
- **Controls:** blanks, comparison standards, replicate injections.
- **Error analysis:** syringe needle damage to column, sample overload
  without inlet focusing, band broadening if solvent not focused,
  poor technique causing leaks.
- **Uncertainty:** high accuracy for discrimination-sensitive analyses;
  technique-dependent precision ±5–10 % `(unverified)`.
- **Limitations:** small injection volumes only; skilled technique; risk
  of column damage; largely superseded by PTV/LVI for trace work.
- **Applications:** accurate quantitation of labile or high-boiling
  compounds, validation of inlet discrimination, forensic/confirmatory
  analysis.

### METHOD-000087 — Programmed Temperature Vaporization (PTV) Injection

- **Category:** sample introduction
- **Principle:** a temperature-programmed inlet cools the sample (or solvent)
  on a liner, then rapidly heats to vaporise analyte onto the column; large
  volumes, dirty samples, and on-column focusing are possible; solvent
  venting mode removes most solvent before analyte transfer.
- **Reagents & samples:** PTV inlet, deactivated liners (packed or coated),
  large-volume syringe/autosampler, optionally sorbent packing for
  analyte trapping.
- **Procedure outline:** cool inlet; inject sample; hold to evaporate
  solvent (vent if used); rapidly heat inlet; open split/column flow to
  transfer analytes; run GC.
- **Measurements:** injection efficiency, solvent vent recovery, detection
  limit, reproducibility.
- **Controls:** blanks, calibration standards, vent efficiency check,
  replicate injections.
- **Error analysis:** incomplete solvent venting (baseline disturbance,
  detector overload), analyte breakthrough during vent if too volatile,
  liner discrimination if temperature ramp wrong.
- **Uncertainty:** ±5–10 % `(unverified)` in routine use.
- **Limitations:** more complex inlet to maintain; method development
  needed per matrix; not all GC systems offer true PTV.
- **Applications:** large-volume injection, dirty extracts, trace analysis
  where solvent must be removed, thermally labile compounds.

### METHOD-000088 — Comprehensive Two-Dimensional Gas Chromatography
(GC×GC)

- **Category:** chromatography (multidimensional)
- **Principle:** two GC columns of different selectivity are coupled by a
  modulator that periodically traps and reinjects fractions of the first-
  dimension effluent onto the second column; produces a 2D contour plot
  (first-dimension retention × second-dimension retention) with greatly
  increased peak capacity and structured group-type patterns.
- **Reagents & samples:** GC×GC system (primary column typically
  30–60 m × 0.25 mm; secondary column 1–2 m × 0.1 mm), cryogenic or
  thermal modulator, fast secondary-column detector (FID or TOF-MS),
  helium carrier gas.
- **Procedure outline:** set primary oven program and secondary oven offset;
  modulator period ~2–8 s; acquire 2D data; process with dedicated software
  (peak detection, alignment, library matching).
- **Measurements:** 2D retention coordinates, peak area, structured
  patterns (e.g., homologous series on ordered grids); identification via
  MS and retention patterns.
- **Controls:** retention-time standards, QC mixture, column performance
  check, replicate runs.
- **Error analysis:** modulation period mismatch to peak width,
  secondary-column overloading, alignment drift in processing, wrap-around
  (second-dimension peaks from adjacent modulation cycles).
- **Uncertainty:** peak areas ~±5–15 % `(unverified)`; identification
  confidence much higher than 1D-GC for complex mixtures.
- **Limitations:** high complexity/cost, specialised software, limited
  absolute quantitation workflows compared with targeted GC-MS/MS.
- **Applications:** petroleum hydrocarbons, essential oils, environmental
  contaminants, flavour/fragrance profiling, forensic ignitable liquids,
  metabolomics.

### METHOD-000089 — Two-Dimensional Liquid Chromatography (LC×LC) and
Heart-Cutting

- **Category:** chromatography (multidimensional)
- **Principle:** fractions from a first-dimension LC separation are
  transferred (heart-cut) to a second column of different selectivity —
  either comprehensive (all effluent modulated) or selective (only chosen
  windows transferred). Dramatically increases peak capacity and enables
  orthogonal separations (e.g., reversed-phase × HILIC, RP × chiral).
- **Reagents & samples:** two LC systems or single system with multiple
  columns, switching valves and loops, second-dimension column sized for
  fast cycles (2D-LC) or longer gradients (heart-cutting), detectors at
  each dimension.
- **Procedure outline (heart-cutting):** run 1D separation; program valve
  to collect target window(s) into loop; re-inject onto second column;
  detect separately or combine. (Comprehensive LC×LC uses modulation
  comparable to GC×GC but less common due to pressure/gradient limits.)
- **Measurements:** 2D retention times, peak capacity product, improved
  resolution of coeluting isomers.
- **Controls:** valve timing calibration, loop volume check, system
  pressure limits, blanks.
- **Error analysis:** transfer timing errors losing analyte, dilution in
  loop affecting second-dimension sensitivity, pressure mismatch between
  dimensions, gradient re-equilibration time limiting 2D speed.
- **Uncertainty:** similar to 1D-LC once optimised; transfer losses few %
  `(unverified)`.
- **Limitations:** instrumental complexity; comprehensive LC×LC rare due
  to hardware; heart-cutting requires knowing which fractions matter.
- **Applications:** peptide/protein mapping, chiral separations,
  natural-product profiling, pharmaceutical impurities, proteomics
  (online 2D for complex samples).

### METHOD-000090 — Supercritical Fluid Chromatography (SFC)

- **Category:** chromatography
- **Principle:** uses supercritical CO₂ (with modifier such as methanol and
  make-up solvent) as mobile phase on packed or capillary columns;
  solubility/density controlled by pressure and temperature; high diffusivity
  gives fast separations with low viscosity; often coupled to UV, PDA, ELSD,
  or MS detection.
- **Reagents & samples:** SFC system (CO₂ pump, modifier pump, column
  oven, back-pressure regulator), columns (bare silica, 2-ethylpyridine,
  amino, diol — normal-phase-like chemistries), modifier (methanol,
  isopropanol), make-up solvent for MS.
- **Procedure outline:** set pressure, temperature, modifier %, gradient;
  equilibrate; inject sample; detect; for preparative SFC, collect
  fractions after depressurisation.
- **Measurements:** retention factor, selectivity, peak shape; chiral
  resolution for enantiomeric excess.
- **Controls:** system suitability mix, column equilibration check,
  replicate injections, pressure stability.
- **Error analysis:** pressure/temperature drift affecting density and
  retention, modifier percentage accuracy, CO₂ purity (moisture/oxygen),
  precipitation in outlet restrictor.
- **Uncertainty:** comparable to HPLC; ±2–5 % `(unverified)`.
- **Limitations:** limited to CO₂-soluble analytes (polar analytes need
  significant modifier); method transfer from HPLC non-trivial; back-pressure
  regulator maintenance.
- **Applications:** chiral separations (pharma), lipids, carotenoids,
  pesticides, preparative purification with fast cycles and easy solvent
  removal.

### METHOD-000091 — Derivatisation for Gas Chromatography
(Silylation, Acylation, Alkylation)

- **Category:** derivatisation
- **Principle:** convert polar, non-volatile, or thermally labile analytes
  into volatile, stable derivatives: silylation replaces active H (–OH,
  –COOH, –NH) with silyl groups; acylation forms esters/amides; alkylation
  (e.g., esterification with BF₃/methanol) methylates carboxyls. Improves
  volatility, peak shape, and detectability.
- **Reagents & samples:** derivatisation reagents (BSTFA/BSA for
  silylation, acetic anhydride/pyridine for acylation, BF₃·MeOH or diazomethane
  alternatives for methylation — diazomethane is hazardous and largely
  superseded), anhydrous solvent, reaction vials, heating block.
- **Procedure outline:** dry sample extract (moisture destroys silylation);
  add reagent + solvent; react at set temperature/time; cool; inject into
  GC directly or after dilution.
- **Measurements:** derivative formation completeness (check for residual
  underivatised peaks), response factor, stability over time.
- **Controls:** derivatisation blank, replicate derivatisations, standard
  derivatisation curve, internal standard added before derivatisation.
- **Error analysis:** incomplete reaction (water, insufficient reagent,
  wrong temperature), reagent degradation, artefact formation, multiple
  derivative species.
- **Uncertainty:** adds a step but improves sensitivity dramatically;
  overall ±5–15 % `(unverified)`.
- **Limitations:** moisture sensitivity (silyl), reagent cost, added
  sample handling increases contamination risk; some analytes decompose
  under derivatisation conditions.
- **Applications:** analysis of sugars, amino acids, fatty acids,
  steroids, drugs, environmental polar organics by GC.

### METHOD-000092 — Oxime Derivatisation of Carbonyl Compounds

- **Category:** derivatisation (GC)
- **Principle:** aldehydes and ketones react with hydroxylamine or
  O-(2,3,4,5,6-pentafluorobenzyl)hydroxylamine (PFBHA) to form oximes; this
  stabilises carbonyls, prevents enolisation/keto-enol ambiguity, and the
  fluorinated oxime enhances electron-capture or MS sensitivity and gives
  characteristic fragments.
- **Reagents & samples:** hydroxylamine hydrochloride or PFBHA, pyridine
  or base catalyst, solvent (e.g., acetonitrile), reaction vial.
- **Procedure outline:** dissolve carbonyl sample in solvent with oxime
  reagent; react (often room temperature to mild heating); inject or
  evaporate and reconstitute.
- **Measurements:** E/Z oxime isomer ratios (informative for structure),
  response, derivative stability.
- **Controls:** reagent blank, standard carbonyls, replicate reactions,
  internal standard.
- **Error analysis:** incomplete reaction for hindered carbonyls, oxime
  hydrolysis on workup, E/Z isomer interconversion, reagent impurities.
- **Uncertainty:** ±5–15 % `(unverified)`.
- **Limitations:** carbonyl-specific; added step; PFBHA cost for the
  fluorinated variant.
- **Applications:** aldehydes/ketones in flavours, environmental
  (e.g., formaldehyde), steroids, reaction monitoring, forensic analysis.

### METHOD-000093 — Derivatisation for LC–MS Detection
(Dansylation, Benzoylation, Pentafluorobenzylation, Nitrobenzoylation)

- **Category:** derivatisation (LC–MS)
- **Principle:** attach chromophoric or ionisable/fluorinated groups to
  improve ESI response, UV detectability, or MS fragmentation: dansyl
  chloride labels amines/thiols (fluorescent + ionisable), benzoyl chloride
  acylates amines/alcohols, pentafluorobenzyl (PFB) derivatives enhance
  negative-mode ESI/ECI or CI-MS sensitivity, 3,5-dinitrobenzoyl chloride
  (DNBC) improves UV/ECD detection.
- **Reagents & samples:** derivatisation reagent, buffer at controlled pH,
  organic solvent, reaction vial; post- or pre-column configuration.
- **Procedure outline:** mix analyte solution with reagent under
  controlled pH/temperature; quench excess reagent; dilute; analyse by
  LC–UV, LC–FL, or LC–MS/MS.
- **Measurements:** derivative yield, response enhancement factor,
  transition selection for MRM.
- **Controls:** reagent blank, reaction completeness check (e.g., residual
  reagent or underivatised analyte), internal standard labelled identically.
- **Error analysis:** pH drift, reagent hydrolysis, competing matrix
  nucleophiles, incomplete reaction for sterically hindered groups.
- **Uncertainty:** ±5–15 % `(unverified)`; isotope-labelled internal
  standards (see METHOD-000094) preferred for quantitation.
- **Limitations:** adds reaction time and validation burden; matrix
  nucleophiles (proteins, amino acids) can consume reagent.
- **Applications:** amino acids, biogenic amines, drugs of abuse, peptides,
  environmental polar analytes at trace levels.

### METHOD-000094 — Isotope Labeling and Isotope Dilution

- **Category:** quantitation strategy / derivatisation-adjacent
- **Principle:** incorporate stable isotopes (²H, ¹³C, ¹⁵N, ¹⁸O) into an
  internal standard identical to the analyte; the isotopologue co-extracts,
  co-derivatises, and co-elutes with the native analyte, correcting for
  recovery losses, matrix effects, and instrument drift. Isotope dilution
  MS uses the isotope ratio for absolute quantitation.
- **Reagents & samples:** isotopically labelled internal standard (e.g.,
  d₃- or ¹³C-labeled analogue), unlabeled calibration standards, same
  extraction/derivatisation workflow as samples.
- **Procedure outline:** spike known amount of labelled IS into sample
  before extraction; process identically to standards; measure analyte/IS
  ratio by MS (MRM transitions for each) or chromatography; quantify from
  ratio vs concentration curve.
- **Measurements:** analyte/IS peak-area or peak-height ratio; isotope
  purity correction if labelled standard not 100 % enriched.
- **Controls:** isotope purity check, absence of natural isotope
  contribution to IS transition, blank, replicate spikes.
- **Error analysis:** isotopic overlap (natural abundance contributing to
  IS channel), incomplete labelling, different recovery if labelled
  standard added post-extraction (then not true IDMS), ion suppression
  differences minimal but possible.
- **Uncertainty:** among the most accurate strategies available;
  ±2–10 % achievable `(unverified)`; gold standard for clinical and
  doping-control assays.
- **Limitations:** cost of labelled standards; must be added at the right
  stage to correct extraction losses; requires MS (or IR for isotope
  shifts) detection.
- **Applications:** clinical assays (testosterone, vitamin D, immunosuppressants),
  doping control, environmental trace analysis, proteomics quantitation.

### METHOD-000095 — Post-Column Derivatisation

- **Category:** detection enhancement (chromatography)
- **Principle:** after chromatographic separation, the effluent passes
  through a reaction coil/mixer where a reagent converts the analyte into a
  more detectable species (fluorescent, coloured, electroactive) before
  reaching the detector — e.g., ninhydrin or o-phthalaldehyde for amino
  acids, post-column ion-pairing for suppressed conductometric detection.
- **Reagents & samples:** derivatisation reagent(s), pumps for reagent
  delivery, mixing coil (PTFE), reaction temperature control, quench/
  detector-compatible mobile phase.
- **Procedure outline:** equilibrate column; start reagent flow; inject
  sample; reagent mixes in coil at set temperature; detect at flow cell
  (fluorescence, UV-Vis, conductivity).
- **Measurements:** derivative response vs concentration; reaction coil
  volume and residence time optimisation.
- **Controls:** reagent blank, system suitability, replicate injections,
  check for reagent-related baseline drift.
- **Error analysis:** reagent precipitation, bubble formation in coil,
  band broadening from extra-column volume, incomplete reaction at high
  flow rates, reagent degradation.
- **Uncertainty:** ±3–10 % `(unverified)`; extra-column dispersion must
  be minimised.
- **Limitations:** added instrumental complexity and reagent consumption;
  some reagents incompatible with MS detection; peak broadening.
- **Applications:** amino acid analysis (ninhydrin/OPA post-column),
  carbohydrate detection (pulsed amperometric or post-column), ion
  chromatography with suppressed conductivity, pharmaceutical impurities.

### METHOD-000096 — In-Situ, Photochemical, and Enzymatic Derivatisation

- **Category:** derivatisation (specialised)
- **Principle:** three related strategies: in-situ derivatisation performs
  the reaction directly in the sample matrix or at the point of analysis
  (e.g., on-fibre, on-tube, or in the GC liner) avoiding transfer steps;
  photochemical derivatisation uses light-driven reactions (e.g.,
  photo-induced electron transfer, photolysis-assisted labelling) for
  mild, selective transformations; enzymatic derivatisation uses enzymes
  (e.g., glucose oxidase, derivatising enzymes in metabolism assays) for
  highly selective conversion.
- **Reagents & samples:** reaction-specific reagents/enzymes/light sources;
  on-fibre or on-tube reagents; immobilised enzymes or soluble enzymes;
  appropriate buffers.
- **Procedure outline:** depends on sub-type — e.g., for on-fibre
  derivatisation, expose coated fibre to reagent vapour after sampling;
  for enzymatic, incubate sample with enzyme under buffered conditions
  then analyse product.
- **Measurements:** conversion yield, selectivity, detection improvement.
- **Controls:** blanks, enzyme/reagent activity checks, replicates,
  comparison to chemical derivatisation.
- **Error analysis:** incomplete conversion, enzyme denaturation,
  photochemical side reactions, matrix interference with light/enzyme.
- **Uncertainty:** variable; ±10–20 % `(unverified)` typical.
- **Limitations:** each sub-type has narrow scope; validation burden high.
- **Applications:** on-fibre derivatisation for SPME-GC, photoaffinity
  labelling research, enzymatic assays for metabolites (e.g., cholesterol
  oxidase methods), in-vivo or in-tissue labelling strategies.

### METHOD-000097 — Enzyme-Linked Immunosorbent Assay (ELISA)

- **Category:** immunoassay
- **Principle:** antigen or antibody immobilised on a microplate binds the
  target; an enzyme-conjugated detection reagent produces a coloured/
  fluorescent product proportional to analyte concentration; absorbance is
  read by a plate reader. Formats: direct, indirect, sandwich, competitive.
- **Reagents & samples:** 96-well microplate (pre-coated or self-coated),
  coating antibody/antigen, blocking buffer (BSA, casein, skim milk),
  sample, detection antibody-enzyme conjugate (HRP, AP), substrate
  (TMB, pNPP, OPD), stop solution, wash buffer.
- **Procedure outline:** coat plate (if not pre-coated); block; add sample
  + detection reagents; incubate with washing; add substrate; read
  absorbance at defined wavelength/time; quantify from standard curve.
- **Measurements:** absorbance at 450 nm (TMB) or 405 nm (pNPP) typical;
  standard curve (4PL or linear); LOD/LOQ; intra/inter-assay CV.
- **Controls:** negative/positive controls on every plate, standard curve
  in duplicate, blanks, spike recovery, hook-effect check for sandwich
  assays at high concentration.
- **Error analysis:** edge effects, inconsistent washing, pipetting error,
  matrix effects, hook effect (prozone) at very high analyte, enzyme
  conjugate degradation, plate-to-plate variation.
- **Uncertainty:** typically ±10–20 % CV `(unverified)`; accuracy depends
  heavily on standard matrix matching.
- **Limitations:** requires plate reader; multi-step manual or automated;
  cross-reactivity; cannot distinguish isoforms unless antibodies specific.
- **Applications:** clinical diagnostics (hormones, infectious disease,
  autoantibodies), food allergen testing, environmental monitoring,
  research biomarker quantitation.

### METHOD-000098 — Chemiluminescent and Other Labelled Immunoassays
(CLIA, RIA, FPIA)

- **Category:** immunoassay
- **Principle:** replace the ELISA colour reaction with a light-producing
  label: chemiluminescence (acridinium ester, luminol, ruthenium labels —
  CLIA), radioisotope (¹²⁵I — RIA), or fluorescence polarisation (FPIA,
  using a fluorescent tracer whose polarisation changes on binding).
  CLIA dominates automated clinical immunoassays due to wide dynamic range
  and no separation wash steps in some formats.
- **Reagents & samples:** CLIA: acridinium-labelled antibody, paramagnetic
  microparticle solid phase, trigger reagents, luminometer. RIA: ¹²⁵I-
  labelled antigen/antibody, charcoal-dextran separation, gamma counter.
  FPIA: fluorescein-labelled tracer, polarisation analyser.
- **Procedure outline (CLIA):** sample + antibody + labelled antigen
  incubate; add microparticles; wash magnetically; add trigger; measure
  light. (RIA: competitive binding, separate bound/free, count.)
  (FPIA: mix tracer + antibody + sample; measure polarisation directly.)
- **Measurements:** relative light units (RLU), counts per minute (cpm),
  millipolarisation units (mP); standard curve; reportable range.
- **Controls:** calibrators, controls at multiple levels, lot-to-lot
  verification, carryover check.
- **Error analysis:** hook effect (CLIA especially), reagent deterioration,
  pipetting, temperature sensitivity, cross-reactivity, radioactive decay
  (RIA), photobleaching (fluorescence).
- **Uncertainty:** CLIA ±5–15 % `(unverified)`; RIA historically ±5–10 %;
  FPIA ±10–20 %.
- **Limitations:** proprietary reagents/kits; CLIA requires specialised
  analyser; RIA uses radioactive material (largely phased out); FPIA limited
  to small analytes.
- **Applications:** high-throughput clinical chemistry (thyroid, cardiac
  markers, tumour markers, therapeutic drug monitoring), research assays.

### METHOD-000099 — Lateral Flow Immunoassay (LFA)

- **Category:** immunoassay / point-of-care
- **Principle:** sample migrates by capillary action through a nitrocellulose
  membrane past test and control lines; target analyte binds labelled
  antibody-gold nanoparticle conjugate and is captured at the test line,
  producing a visible colour; control line confirms flow. Qualitative or
  semi-quantitative.
- **Reagents & samples:** lateral flow cassette (sample pad, conjugate pad,
  nitrocellulose membrane with test/control lines, absorbent pad),
  colloidal gold or fluorescent/latex labels, sample (blood, urine, saliva,
  swab extract).
- **Procedure outline:** apply sample to sample pad; wait defined time;
  read visual lines or quantify with reader (reflectance, fluorescence).
- **Measurements:** presence/absence of test line; reader gives intensity/
  concentration estimate vs calibrators.
- **Controls:** control line must appear; run known positive/negative
  controls periodically; check cassette lot.
- **Error analysis:** insufficient sample volume, viscous matrix slowing
  flow, hook effect at very high analyte, line intensity subjectivity,
  humidity/temperature effects on membrane.
- **Uncertainty:** qualitative high reliability; semi-quantitative ±30–50 %
  `(unverified)`; not a substitute for quantitative methods.
- **Limitations:** binary/semi-quantitative; limited sensitivity vs lab
  methods; reader-dependent quantitation; single-use disposables.
- **Applications:** pregnancy tests, rapid infectious disease tests (flu,
  COVID-19, malaria, HIV), drug screening, food safety screening.

### METHOD-000100 — Microfluidic Assays and Lab-on-a-Chip

- **Category:** assay platform / miniaturised analysis
- **Principle:** microfabricated channels (typically 10–500 µm) manipulate
  nanolitre volumes of sample and reagents through laminar flow, diffusion,
  or active control (valves, pumps, electrodes); enables rapid mixing,
  separation, reaction, and detection in a compact device.
- **Reagents & samples:** microfluidic chip (glass, PDMS, thermoplastics),
  reagents/antibodies/enzymes, sample, external pumps or on-chip pressure
  sources, detector (optical, electrochemical, fluorescence).
- **Procedure outline:** prime channels; load sample and reagents; allow
  reactions/separations to proceed; detect at integrated sensor; read out
  signal.
- **Measurements:** analyte concentration, reaction kinetics, cell counts;
  often with calibration curves or internal controls on-chip.
- **Controls:** on-chip reference channels, blanks, replicate chips,
  surface treatment consistency (PDMS adsorption issues).
- **Error analysis:** channel clogging, bubble formation, PDMS absorption
  of hydrophobic molecules, surface chemistry variability, fabrication
  tolerances.
- **Uncertainty:** highly variable by platform; ±10–30 % `(unverified)`;
  improves with on-chip calibration.
- **Limitations:** specialised fabrication; limited throughput per device;
  integration of complex workflows challenging; regulatory validation
  required for clinical use.
- **Applications:** point-of-care diagnostics, cell sorting/analysis,
  organ-on-chip, droplet microfluidics for single-cell analysis, portable
  chemical analysis.

### METHOD-000101 — Point-of-Care Testing and Wearable / Continuous
Sensors

- **Category:** clinical / sensing methods
- **Principle:** POCT brings near-patient testing to clinics, pharmacies,
  or homes using lateral flow, handheld analysers, or smartphone-based
  readers. Wearable/implantable sensors (e.g., continuous glucose monitors)
  use enzymatic or affinity-based electrochemical/optical transduction on
  miniaturised probes to record analyte levels continuously.
- **Reagents & samples:** POCT cartridges/reagents; wearable sensors
  (CGM: glucose oxidase or GDH-FAD on flexible filament; sweat/saliva
  sensors), reader devices, calibration solutions.
- **Procedure outline (POCT):** collect specimen, apply to device, follow
  protocol, read result. (CGM: insert sensor filament under skin, calibrate
  per manufacturer, read via receiver/smartphone; sensor reports
  interstitial glucose every 1–15 min.)
- **Measurements:** qualitative/semi-quantitative test results; continuous
  time-series analyte data (glucose mg/dL or mmol/L).
- **Controls:** control solutions/strips, lot checks, sensor calibration
  against reference meter, signal quality indicators.
- **Error analysis:** user technique variability, temperature effects,
  biofouling of sensor surface, lag time (interstitial vs blood glucose),
  strip lot variability.
- **Uncertainty:** POCT ±10–20 % for quantitative devices `(unverified)`;
  CGM MARD (mean absolute relative difference) typically 8–12 % vs
  reference `(unverified)`.
- **Limitations:** regulatory scope (many are screening/monitoring, not
  diagnostic); sensor lifetime limited (days–weeks); calibration drift.
- **Applications:** diabetes management, infectious disease screening,
  coagulation monitoring (INR home testing), environmental exposure
  monitoring.

### METHOD-000102 — Blood Gas Analysis and Coagulation Testing

- **Category:** clinical laboratory methods
- **Principle:** blood gas analysers measure pH, pCO₂, and pO₂ in whole
  blood (or plasma) using potentiometric (pH glass electrode),
  amperometric (Clark O₂ electrode, Severinghaus CO₂ electrode) sensors,
  plus calculated parameters (HCO₃⁻, base excess, SaO₂, anion gap).
  Coagulation testing measures clotting times (PT/INR, aPTT) and factors
  using optical or mechanical detection of clot formation.
- **Reagents & samples:** blood gas analyser with electrode module,
  calibrant solutions (precision/accuracy gases), heparinised whole blood
  syringes; coagulation analyser with thromboplastin/activator reagents,
  citrated plasma.
- **Procedure outline (blood gas):** draw anaerobic heparinised sample,
  mix, aspirate into analyser within minutes; analyser auto-calibrates and
  measures; report pH/pCO₂/pO₂ + calculated values. (Coagulation: collect
  citrate plasma, mix with reagent, measure time to clot optically or
  mechanically; report seconds and INR for PT.)
- **Measurements:** pH (±0.005), pCO₂ (±2 mmHg), pO₂ (±3 % of reading)
  typical specs `(unverified)`; PT/aPTT seconds, INR dimensionless.
- **Controls:** two-point/three-point calibration each run, controls at
  normal and abnormal levels, clot-detection verification.
- **Error analysis:** air bubbles or delay in analysis (glycolysis,
  CO₂ loss), electrode drift, haematocrit effects, lipaemia/icterus,
  under-filled citrate tubes affecting coagulation results.
- **Uncertainty:** blood gas ±2–5 % for pCO₂/pO₂ `(unverified)`;
  coagulation ±5–10 %.
- **Limitations:** requires fresh specimens and specialised analysers;
  calculated parameters depend on input accuracy; interferences from
  dysproteinaemia.
- **Applications:** critical care, respiratory monitoring, metabolic
  assessment, anticoagulation management.

### METHOD-000103 — Flow Cytometry

- **Category:** cell analysis / bioanalysis
- **Principle:** cells in single-file suspension pass through a focused
  laser beam; scattered light (forward/side scatter) and fluorescence
  emission from labelled antibodies/dyes are collected by detectors;
  multi-parameter data (typically 10–50+ parameters) characterise cell
  populations at rates of thousands of cells per second.
- **Reagents & samples:** flow cytometer, sheath fluid, sample suspension
  (single cells, no clumps), fluorophore-conjugated antibodies/dyes,
  compensation controls, calibration beads (e.g., Rainbow beads).
- **Procedure outline:** prepare single-cell suspension, stain with
  antibody panel, fix if needed, run at defined flow rate, collect events,
  analyse with gating strategy.
- **Measurements:** event count, fluorescence intensity per channel,
  scatter parameters; population frequencies (% of parent), MFI.
- **Controls:** unstained/secondary-only controls, fluorescence minus-one
  (FMO) controls, compensation controls, calibration beads, viability
  dye.
- **Error analysis:** cell clumping/doublets, autofluorescence, spectral
  overlap requiring compensation, photobleaching, non-specific binding,
  instrument drift.
- **Uncertainty:** population frequencies ±1–5 % absolute `(unverified)`;
  rare populations (<0.1 %) need many events.
- **Limitations:** requires single-cell suspension (no solid tissue);
  expensive instrumentation and reagents; expert gating needed; cannot
  see morphology.
- **Applications:** immunophenotyping (leukaemia/lymphoma diagnosis),
  cell cycle analysis, apoptosis, proliferation, minimal residual disease,
  receptor occupancy studies.

### METHOD-000104 — Cell Sorting (Fluorescence-Activated Cell Sorting,
FACS)

- **Category:** cell separation / preparative flow cytometry
- **Principle:** extension of flow cytometry where the stream is broken
  into droplets; droplets containing target cells (based on fluorescence/
  scatter gates) receive a charge and are deflected by electrostatic
  plates into collection tubes — physically separating defined populations
  at rates up to ~10⁵–10⁶ cells/s (conventional) or higher with spectral
  sorters.
- **Reagents & samples:** cell sorter, sheath fluid, sorting buffer
  (with protein to prevent sticking), collection tubes with buffer,
  fluorescent labels as for flow cytometry.
- **Procedure outline:** prepare and stain cells, define sort gates,
  run sort with defined purity/speed mode, collect sorted populations,
  reanalyse aliquot for purity, culture or extract for downstream assays.
- **Measurements:** sort rate, recovery, purity (reanalysis), viability
  post-sort.
- **Controls:** sort precision beads, reanalysis of sorted fraction,
  viability check, no-sort control.
- **Error analysis:** abort rate (coincident events), cell loss in tubing,
  viability loss from shear/charge, contamination between sorted
  fractions, gate too broad/narrow.
- **Uncertainty:** purity typically >95–99 % achievable `(unverified)`;
  recovery lower for rare populations.
- **Limitations:** cells must survive sorting conditions; sorting rare
  populations is slow; requires significant expertise and instrumentation.
- **Applications:** isolation of specific cell types for culture,
  sequencing (single-cell prep), functional assays, CAR-T manufacturing,
  rare cell enrichment.

### METHOD-000105 — Confocal Laser Scanning Microscopy

- **Category:** fluorescence microscopy
- **Principle:** a focused laser scans the sample point-by-point;
  a pinhole at the detection path rejects out-of-focus light, producing
  optical sections; multiple sections are stacked to build 3D images;
  spectral detectors separate fluorophores; often combined with FRAP,
  FRET, photoactivation, or live-cell imaging.
- **Reagents & samples:** confocal microscope (inverted/upright),
  coverslips, mounting medium, fluorophore-labelled samples (fixed or
  live), immersion oil for high-NA objectives.
- **Procedure outline:** mount sample, select objective/laser lines,
  set pinhole size, scan region, collect z-stack or time series,
  process/deconvolve, analyse with image software.
- **Measurements:** fluorescence intensity per pixel, co-localisation
  coefficients, FRAP recovery curves, FRET efficiency, 3D morphology.
- **Controls:** single-stain controls for spectral unmixing, unstained
  autofluorescence control, instrument calibration (beads), laser power
  stability.
- **Error analysis:** photobleaching, phototoxicity in live cells,
  spectral bleed-through, pinhole misalignment, refractive index mismatch
  in thick samples, pixel saturation.
- **Uncertainty:** intensity measurements semi-quantitative ±10–30 %
  `(unverified)`; morphology/co-localisation robust.
- **Limitations:** diffraction-limited resolution (~200 nm lateral);
  photobleaching limits long acquisitions; requires fluorophores;
  expensive instrumentation.
- **Applications:** cell biology, neurobiology, developmental biology,
  pathology research, materials science fluorescence imaging.

### METHOD-000106 — Super-Resolution and Expansion Microscopy

- **Category:** advanced fluorescence microscopy
- **Principle:** two related approaches beat the diffraction limit:
  super-resolution techniques (STED — stimulated emission depletion;
  PALM/STORM — photoactivatable localisation microscopy) achieve ~20–50 nm
  resolution by temporally separating fluorophore emission; expansion
  microscopy physically embeds the sample in a swellable hydrogel that
  expands ~4× isotropically, then images with a conventional microscope —
  effective resolution ~60–70 nm.
- **Reagents & samples:** STED: depletion laser, STED-compatible dyes.
  PALM/STORM: photoactivatable/photoswitchable dyes or proteins, TIRF or
  HILO illumination. Expansion: acrylamide/sodium acrylate hydrogel,
  anchoring chemistry, digestion enzymes, conventional microscope.
- **Procedure outline:** for super-resolution, optimise laser powers and
  acquisition; reconstruct from localisation data. For expansion, anchor
  sample to gel, polymerise, digest proteins, expand in water, image
  with confocal/widefield.
- **Measurements:** localisation precision, resolved structure size,
  cluster counts, synaptic vesicle distributions, nuclear pore organisation.
- **Controls:** calibration samples (e.g., microtubules, nuclear pores),
  replicate expansions, antibody validation.
- **Error analysis:** localisation errors in PALM/STORM, photobleaching
  during acquisition, expansion anisotropy/distortion, epitope loss during
  digestion, antibody penetration issues.
- **Uncertainty:** localisation precision ~10–30 nm `(unverified)`;
  expansion factor ~4× ± variation.
- **Limitations:** specialised reagents/instruments; acquisition times
  longer; expansion requires optimisation per sample; super-resolution
  limited to thin samples for some techniques.
- **Applications:** synapse organisation, nuclear architecture, pathogen
  structure, membrane protein clustering, cytoskeleton ultrastructure.

### METHOD-000107 — Light-Sheet / Selective Plane Illumination
Microscopy (SPIM)

- **Category:** fluorescence microscopy
- **Principle:** a thin sheet of light illuminates only the focal plane
  being imaged, while detection is perpendicular; only illuminated
  molecules fluoresce, dramatically reducing photobleaching and
  phototoxicity compared with point-scanning confocal; enables rapid 3D
  imaging of living samples over hours to days.
- **Reagents & samples:** light-sheet microscope, cleared or live samples,
  detection objective perpendicular to illumination, sample mounting in
  agarose or cleared tissue, fluorescent labels.
- **Procedure outline:** mount/clear sample, align light sheet, acquire
  z-stack by moving sample or sheet, time-lapse as needed, process with
  deconvolution/fusion software.
- **Measurements:** 3D morphology, cell dynamics, development time-lapse,
  large-volume reconstructions.
- **Controls:** sheet alignment, laser power stability, sample drift
  compensation, single-view vs multi-view fusion checks.
- **Error analysis:** sheet thickness/pixelation artifacts, shadowing from
  opaque structures, sample drift, photobleaching still occurs but slower,
  clearing-induced tissue distortion.
- **Uncertainty:** structural measurements robust; intensity semi-
  quantitative `(unverified)`.
- **Limitations:** requires specialised mounting/clearing for thick
  samples; resolution lower than confocal laterally (~300–500 nm
  typical `(unverified)`); limited commercial availability.
- **Applications:** developmental biology (embryo imaging), cleared tissue
  imaging, organoid imaging, neuroscience (larval zebrafish), long-term
  live imaging.

### METHOD-000108 — Fluorescence Lifetime Imaging (FLIM), FRET, and FRAP
Microscopy

- **Category:** advanced fluorescence microscopy
- **Principle:** FLIM measures fluorescence decay time (lifetime, τ) rather
  than intensity — lifetime is independent of concentration and
  photobleaching, sensitive to environment (pH, polarity, binding).
  FRET (Förster resonance energy transfer) measures non-radiative energy
  transfer between donor/acceptor pairs (distance ~1–10 nm) as a molecular
  ruler. FRAP (fluorescence recovery after photobleaching) measures
  diffusion/mobility by photobleaching a region and timing fluorescence
  recovery; FLIP complements by measuring loss elsewhere.
- **Reagents & samples:** FLIM: TCSPC or frequency-domain lifetime
  attachment to microscope, lifetime-appropriate dyes. FRET: donor/
  acceptor pairs (e.g., CFP/YFP, GFP/mCherry), sensitised emission or
  FLIM-FRET. FRAP: high-power bleaching laser, GFP-tagged proteins.
- **Procedure outline:** acquire images with lifetime/FRET/FRAP modules;
  for FLIM fit decay curves pixel-by-pixel; for FRET measure donor
  quenching/acceptor sensitisation or lifetime shortening; for FRAP
  bleach ROI, monitor recovery curve, fit diffusion model.
- **Measurements:** lifetime τ (ns), FRET efficiency E = 1 − τ_DA/τ_D,
  diffusion coefficient D or mobile fraction from FRAP curve.
- **Controls:** donor-only/acceptor-only controls for FRET, bleach-only
  control for FRAP, instrument response function calibration for FLIM.
- **Error analysis:** photon statistics in lifetime fitting, spectral
  bleed-through in FRET, bleach depth/area consistency in FRAP, cell
  movement during acquisition.
- **Uncertainty:** lifetime ±50–100 ps achievable `(unverified)`; FRET
  efficiency ±5–10 %; FRAP D ±10–20 %.
- **Limitations:** requires specialised detectors/software; photon-hungry
  techniques; interpretation requires careful controls.
- **Applications:** protein-protein interactions, conformational changes,
  membrane dynamics, enzyme activity sensors, drug binding studies.

### METHOD-000109 — Mass Spectrometry Imaging (DESI, MALDI Imaging, SIMS)

- **Category:** spatially resolved mass spectrometry
- **Principle:** raster a focused probe or desorption beam across a tissue
  section; at each pixel collect a mass spectrum; reconstruct ion
  distribution images. DESI (desorption electrospray ionisation) uses
  charged solvent spray at atmospheric pressure; MALDI imaging uses a
  matrix-coated section with pulsed laser desorption/ionisation; SIMS
  (secondary ion mass spectrometry) uses a focused ion beam for elemental/
  isotopic imaging at sub-µm resolution; nanoSIMS achieves ~50–100 nm.
- **Reagents & samples:** MSI-capable mass spectrometer, tissue sections
  (~10 µm) on conductive slides, matrix (MALDI: DHB, CHCA, 9-AA), DESI
  solvent (e.g., methanol/water with acid), SIMS primary ion beam.
- **Procedure outline:** prepare/section tissue, apply matrix or mount;
  optimise spatial resolution and ionisation; raster-collect spectra;
  process with imaging software; co-register with optical/histology images.
- **Measurements:** ion intensity maps per m/z, co-localisation analysis,
  region-specific spectra, metabolite/lipid distributions.
- **Controls:** matrix-only blanks, adjacent section histology, internal
  standards spotted on section, instrument calibration.
- **Error analysis:** matrix inhomogeneity (MALDI), ion suppression
  gradients, section thickness variation, delocalisation during
  desorption, registration errors with optical images.
- **Uncertainty:** relative distributions reliable; absolute quantitation
  requires standards on-tissue `(unverified)`.
- **Limitations:** spatial resolution vs sensitivity trade-off; matrix
  effects strong; data analysis complex; requires specialised software.
- **Applications:** drug distribution in tissues, metabolite/lipid
  mapping, cancer biomarker discovery, neurochemistry, toxicology,
  forensic analysis.

### METHOD-000110 — Histochemistry and In-Situ Molecular Methods
(IHC, IF, FISH, RNAscope)

- **Category:** tissue-based molecular detection
- **Principle:** detect specific proteins or nucleic acids in tissue
  sections: immunohistochemistry (IHC) uses antibody-enzyme conjugates
  (HRP/DAB or AP) producing colour; immunofluorescence (IF) uses
  fluorescent antibody conjugates; FISH (fluorescence in situ
  hybridisation) uses fluorescently labelled DNA/RNA probes for specific
  sequences; RNAscope uses probe amplification (e.g., branched DNA) for
  single-molecule sensitivity of RNA transcripts.
- **Reagents & samples:** tissue sections (FFPE or frozen), primary and
  secondary antibodies, detection reagents (DAB, fluorescent secondaries),
  FISH probes, RNAscope probe sets, microscope or slide scanner.
- **Procedure outline:** deparaffinise/retrieve antigens if FFPE, block,
  incubate primary antibody/probe, wash, detect, counterstain, mount,
  image or scan.
- **Measurements:** staining intensity, positive cell counts, subcellular
  localisation, transcript counts per cell (RNAscope).
- **Controls:** positive/negative tissue controls, isotype controls,
  omit-primary control, RNAscope positive/negative control probes,
  housekeeping gene control.
- **Error analysis:** antigen retrieval variability, antibody batch
  differences, autofluorescence, probe penetration issues in thick
  sections, RNAscope signal degradation.
- **Uncertainty:** semi-quantitative for IHC/IF; RNAscope more
  quantitative but still requires careful normalisation `(unverified)`.
- **Limitations:** requires tissue sections and specialised reagents;
  FFPE processing can mask epitopes; interpretation subjective without
  digital pathology tools.
- **Applications:** cancer diagnosis/prognosis (ER/PR/HER2, PD-L1),
  infectious disease detection, neuroscience (gene expression mapping),
  developmental biology.

### METHOD-000111 — Spatial Transcriptomics

- **Category:** spatially resolved omics
- **Principle:** capture mRNA from tissue sections onto spatially barcoded
  arrays (spots or beads); each capture spot has a unique barcode; after
  sequencing, transcripts are mapped back to their spatial coordinates,
  generating gene-expression maps co-registered with histology.
- **Reagents & samples:** spatial transcriptomics platform (e.g.,
  Visium-type array slides, slide-seq, Stereo-seq, MERFISH/seqFISH+
  in situ methods), tissue sections, library prep reagents, sequencer.
- **Procedure outline:** place fresh-frozen or FFPE section on array,
  permeabilise to release mRNA, capture on barcoded spots, reverse
  transcribe, amplify, sequence, align reads to reference, generate
  spatial expression maps.
- **Measurements:** gene counts per spot/cell, spatial clustering,
  differential expression between regions, cell-type deconvolution.
- **Controls:** array QC, sequencing depth, negative control spots,
  histology co-registration check, replicate sections.
- **Error analysis:** permeabilisation time optimisation (too short =
  low capture, too long = diffusion blur), tissue folding, RNA
  degradation in FFPE, spot size limits resolution (~55 µm for Visium
  `(unverified)`; subcellular for in situ methods).
- **Uncertainty:** depends on platform; spot-level counts variable;
  single-cell resolution requires specialised platforms `(unverified)`.
- **Limitations:** fresh-frozen preferred for many platforms; resolution
  vs gene sensitivity trade-off; requires sequencing infrastructure.
- **Applications:** tumour microenvironment mapping, brain region
  expression, developmental patterning, biomarker discovery with
  spatial context.

### METHOD-000112 — Single-Cell Multiomics
(scRNA-seq, scATAC-seq, Multiome, Proteomics)

- **Category:** single-cell omics
- **Principle:** isolate individual cells (droplet microfluidics,
  microwells, or combinatorial indexing) and profile their molecular
  state: scRNA-seq sequences transcripts per cell; scATAC-seq maps
  chromatin accessibility; 10x Multiome measures both from the same cell;
  single-cell proteomics (CyTOF, CITE-seq, single-cell Western) measures
  proteins; metabolomics uses specialised MS or imaging.
- **Reagents & samples:** single-cell platform (droplet-based like
  10x Chromium, microwell, or plate-based Smart-seq), cell suspension
  (viability >90 % critical), barcoding reagents, library prep kits,
  sequencer or mass cytometer.
- **Procedure outline:** prepare single-cell suspension, encapsulate/
  barcode cells, lyse, reverse transcribe/tag, amplify, sequence or
  detect; analyse with dedicated pipelines (Cell Ranger, Seurat, etc.).
- **Measurements:** transcripts/UMIs per cell, detected genes, clustering,
  marker genes, trajectory inference, chromatin accessibility peaks.
- **Controls:** viability check, doublet detection, ambient RNA
  correction, empty-droplet controls, sequencing saturation metrics.
- **Error analysis:** cell stress during dissociation, doublets/multiplets,
  ambient RNA contamination, dropout (zero-inflation), batch effects,
  dissociation-induced artefacts.
- **Uncertainty:** highly variable by platform; typically detect
  ~1,000–5,000 genes per cell for droplet scRNA-seq `(unverified)`;
  quantitative comparisons need careful normalisation.
- **Limitations:** requires fresh tissue and expertise; dissociation
  biases cell types; cost per cell adds up; analysis complexity high.
- **Applications:** cell atlas projects, tumour heterogeneity, immune
  profiling, developmental trajectories, drug response at single-cell
  resolution.

### METHOD-000113 — Digital Pathology and AI-Assisted Diagnosis

- **Category:** computational pathology / diagnostics
- **Principle:** whole-slide scanners digitise histology slides at high
  resolution; computational algorithms (classical image analysis,
  machine learning, deep learning models, foundation models) analyse
  images for detection, quantification, or classification — e.g., tumour
  detection, Gleason grading, biomarker scoring (HER2, PD-L1), mitotic
  counting, fibrosis quantification.
- **Reagents & samples:** whole-slide scanner, digital slide files
  (SVS, NDPI, CZI), image analysis software, validated AI algorithms
  or trained models, original glass slides for confirmation.
- **Procedure outline:** scan slide, QC image quality, run AI analysis
  or manual digital annotation, pathologist reviews AI output, sign out
  report, archive digital slide.
- **Measurements:** AI-derived scores (e.g., tumour percentage, biomarker
  H-score), mitotic counts, region annotations; pathologist concordance.
- **Controls:** scanner calibration, known-positive/negative slide sets
  for algorithm validation, pathologist review of all AI outputs,
  proficiency testing.
- **Error analysis:** scanning artefacts (blur, stitching), colour
  variation between scanners/stains, tissue folds/tears, algorithm
  bias on underrepresented populations, over-reliance on AI without
  pathologist review.
- **Uncertainty:** AI performance varies by task; well-validated
  algorithms can achieve pathologist-level or better performance on
  specific tasks `(unverified)`; requires ongoing monitoring.
- **Limitations:** regulatory approval required for diagnostic use;
  infrastructure costs; pathologist expertise still essential; dataset
  bias risks.
- **Applications:** primary diagnosis support, biomarker quantification,
  clinical trials (central review), telepathology, research image
  analysis at scale.
