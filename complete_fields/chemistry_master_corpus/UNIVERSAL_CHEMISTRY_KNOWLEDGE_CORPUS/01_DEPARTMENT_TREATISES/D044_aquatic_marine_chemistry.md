---
title: "D044 — Aquatic and Marine Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D044_aquatic_marine_chemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D044 — Aquatic and Marine Chemistry
- Domain ID: D044
- Department: IX — Environmental, Earth and Specialized Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: quantitative extensions to §20 —
  conservative mixing, conditional speciation, benthic flux, ³H–³He age,
  Chesapeake/Baltic/coral-Ω case studies, density stratification; added
  §20.9–§20.17)
- Authoring agent: specialist I
- Status: draft (deepened pass: §19 carbonate/pump budgets; v0.3 + v0.4 passes)
- Cross-references: D005, D026, D041, D042, D045, D080, D031, D067, D068

## 1. Definition and scope

Aquatic chemistry is the study of chemical processes in water — the solvent, the solutes, the interfaces (air–water, sediment–water, particle–water), and the chemical transformations that occur in freshwater, estuarine, coastal, and open-ocean systems. Marine chemistry is its saltwater subset, emphasizing the unique chemistry of seawater (high ionic strength, major-ion composition dominated by Na⁺/Cl⁻, pressure effects, and the biological pump). Together they cover acid–base equilibria, complexation, redox chemistry, gas exchange, sediment–water interactions, nutrient cycles, eutrophication, ocean acidification, and contaminant fate.

The field is fundamentally about **speciation**: total concentrations of metals, nutrients, and contaminants mean little without knowing their chemical forms (free ions, complexes, precipitates, colloids, gases, particles). Stumm & Morgan's dictum that "the chemistry of natural waters is the chemistry of their interfaces" remains central.

## 2. History

- **19th century foundations.** Alexander Pettenkofer (gas exchange in water); Justus von Liebig's work on plant nutrients (1840s) and the law of the minimum; Édouard Berthollet/Claude Berthollet earlier work on seawater composition. John Murray and Wyville Thomson's Challenger expedition (1872–76) established oceanography as data-driven science.
- **Early 20th century.** Hans Pettersson's oceanographic chemistry; Kurt Buch's work on water chemistry; G. E. Hutchinson's limnology treatises (1940s–50s) formalized lake chemistry, stratification, nutrient limitation. Roger Revelle and Hans Suess coined "more CO₂ in atmosphere" warning (1957); Revelle factor describes ocean CO₂ uptake capacity.
- **1950s–1960s.** Harold Urey, Harmon Craig, Wallace Broecker developed stable-isotope oceanography and radiocarbon dating of deep water; Broecker's "great ocean conveyor" concept. Chemical oceanography matured: nutrients (NO₃⁻, PO₄³⁻, Si), oxygen minimum zones, carbonate system characterization.
- **1970s–1980s.** Eutrophication recognized as major water-quality problem; Great Lakes phosphorus control (detergent phosphate bans, 1970s); N and P cycling in coastal dead zones (Gulf of Mexico hypoxia documented); acid rain effects on lakes (liming experiments); blackwater river chemistry; trace-metal speciation studies.
- **1990s–2000s.** Ocean acidification recognized (Kleypas, Caldeira, Feely work); "Aragonite saturation horizon" shoaling documented; harmful algal blooms (HABs) linked to nutrient enrichment and warming; microplastics recognized (Thompson et al. 2004); emerging contaminants (pharmaceuticals) detected in waterways.
- **2010s–present.** Ocean deoxygenation quantified; marine heatwaves; coral bleaching chemistry; "dead zones" expanding; mercury methylation mechanisms clarified; PFAS in drinking water and ocean; microplastic/nanoplastic analytical challenges; coastal hypoxia and acidification interactions; biological pump sensitivity to warming.

## 3. Mathematical framework

**Carbonate system equilibria.** The most important acid–base system in natural waters:

$$ \mathrm{CO_2(aq)} + \mathrm{H_2O} \rightleftharpoons \mathrm{H_2CO_3^*} \rightleftharpoons \mathrm{H^+} + \mathrm{HCO_3^-} \rightleftharpoons 2\mathrm{H^+} + \mathrm{CO_3^{2-}} \tag{EQN-D044-01}$$

where H₂CO₃* = H₂CO₃ + CO₂(aq) (combined). Equilibrium constants:

$$ K_1 = \frac{[H^+][HCO_3^-]}{[CO_2^*]} \approx 10^{-6.3} \quad (25\ °C, I=0) \tag{EQN-D044-02}$$

$$ K_2 = \frac{[H^+][CO_3^{2-}]}{[HCO_3^-]} \approx 10^{-10.3} \quad (25\ °C, I=0) \tag{EQN-D044-03}$$

In seawater, apparent constants ($K_1', K_2'$) on the seawater scale account for ionic strength and ion pairing; values differ from freshwater thermodynamic constants. Typical seawater values (25 °C, S=35): pK₁' ≈ 5.86, pK₂' ≈ 8.92 (unverified exact — consult DOE 1994 handbook).

**Alkalinity and charge balance.** Total alkalinity (TA) is conservative to CO₂ exchange:

$$ \mathrm{TA} = [HCO_3^-] + 2[CO_3^{2-}] + [B(OH)_4^-] + [OH^-] - [H^+] + \dots \tag{EQN-D044-04}$$

Charge balance: $\sum c_i z_i = \sum a_j z_j$ (positive = negative charges). CO₂ system solved given two of {pH, DIC, TA, pCO₂}; pCO₂ calculated:

$$ pCO_2 = \frac{[CO_2^*]}{K_H} \tag{EQN-D044-05}$$

$K_H$ = CO₂ solubility constant (mol kg⁻¹ atm⁻¹), temperature/salinity dependent. Typical surface ocean pCO₂ ~280–420 μatm varying with biology and temperature.

**Saturation state and carbonate mineral equilibrium.**

$$ \Omega = \frac{[Ca^{2+}][CO_3^{2-}]}{K_{sp}} \tag{EQN-D044-06}$$

For calcite: $K_{sp} \approx 10^{-6.4}$ (seawater scale, 25 °C, S=35; unverified exact). $\Omega > 1$ → supersaturated (calcite/aragonite stable); $\Omega < 1$ → undersaturated (dissolution). Aragonite more soluble than calcite (higher $K_{sp}$). Surface ocean Ω_calcite ~4–6, Ω_aragonite ~2–4; deep ocean approaches undersaturation for aragonite (~Ω<1 below saturation horizon).

**Speciation and complexation.** Conditional constants $K'$ adjusted for pH, ionic strength, competing ligands. Natural ligands (humic/fulvic acids, siderophores) strongly complex metals (Fe, Cu, Zn); only free-ion activity drives uptake/toxicity (BLM).

**Henry's law for gases.** $H = p/C$ or $C = k_H p$; gas exchange flux:

$$ F = k_L (C_{eq} - C_{bulk}) \quad (\text{mol m}^{-2} s^{-1}) \tag{EQN-D044-07}$$

$k_L$ = piston velocity (m s⁻¹, ~1–10 cm s⁻¹ typical; wind-dependent, Wanninkhof parameterization). $C_{eq} = k_H p_{gas}$ equilibrium concentration.

**First-order reactions.** Photolysis, hydrolysis, microbial decay follow $k$ first-order (d⁻¹); half-life $t_{1/2} = \ln 2/k$.

**Diffusion in sediments.** Fick's first law $J = -D_s \frac{\partial C}{\partial x}$; pore-water diffusion $D_s$ ~0.5–0.7 × molecular diffusion depending on tortuosity.

## 4. Physics

- **Gas exchange:** two-film model; Schmidt number $Sc = \nu/D$ (kinematic viscosity / molecular diffusivity); piston velocity parameterized by wind speed squared: $k_L \propto u_{10}^2$ (Wanninkhof 1992: $k_L = 0.31 u_{10}^2 (Sc/660)^{-1/2}$ for steady wind; unverified coefficients vary by formulation).
- **Optics and photochemistry:** light attenuation $I(z) = I_0 e^{-K_d z}$; $K_d$ (diffuse attenuation coefficient, m⁻¹) depends on chlorophyll, CDOM, particles; euphotic zone depth $z_{eu} = \ln(I_0/I_k)/K_d$ where $I_k$ = light compensation intensity (~1% surface PAR).
- **Density stratification:** thermal stratification (epilimnion/thermocline/hypolimnion); halocline in estuaries; pycnocline controls mixing; turnover (spring/fall overturn in temperate lakes).
- **Circulation:** wind-driven surface currents, geostrophic flow, Ekman transport, upwelling/downwelling, thermohaline circulation (global conveyor ~1000-yr timescale for deep water).
- **Sediment physics:** settling velocities (Stokes: $v = \frac{2}{9} \frac{(\rho_p - \rho_w) g r^2}{\mu}$ for small particles); resuspension by bottom shear stress; bioturbation by organisms.
- **Pressure effects:** deep-sea organisms and chemistry affected by pressure (1 bar per 10 m); pressure effect on pK (carbonate equilibria shift with pressure).

## 5. Atomic and molecular chemistry

**Major ions in seawater** (salinity ~35, mass fraction ~3.5%):

- Cations: Na⁺ (~10.8 g kg⁻¹), Mg²⁺ (~1.29), Ca²⁺ (~0.41), K⁺ (~0.40), Sr²⁺ (~0.008), minor others.
- Anions: Cl⁻ (~19.4 g kg⁻¹), SO₄²⁻ (~2.71), HCO₃⁻ (~0.14), Br⁻ (~0.067), F⁻ (~0.0013), minor.
- Conservative mixing: major-ion ratios constant; salinity varies with freshwater input.

**Nutrient species:**

- Nitrogen: NO₃⁻, NO₂⁻, NH₄⁺, organic N (urea, amino acids, DON); N₂ (dissolved, ~in equilibrium with atmosphere).
- Phosphorus: PO₄³⁻ species (H₃PO₄, H₂PO₄⁻, HPO₄²⁻, PO₄³⁻; pK₁≈2.15, pK₂≈7.2, pK₃≈12.3), polyphosphates, organic P.
- Silicon: silicic acid Si(OH)₄ (silicate) → opal (biogenic silica); Si:C:N:P stoichiometry (Redfield ~106:16:1 for C:N:P).
- Iron: Fe²⁺/Fe³⁺, colloidal Fe, organic complexes; Fe limitation in high-nutrient low-chlorophyll (HNLC) regions.
- Trace metals: Mn, Zn, Cu, Co, Ni, Cd, Pb — speciation critical.

**Carbon species:** CO₂(aq), H₂CO₃*, HCO₃⁻, CO₃²⁻, organic carbon (DOC/POC), DIC = CO₂ + HCO₃⁻ + CO₃²⁻.

**Gas species:** O₂ (solubility ~5–6 mg L⁻¹ at 25 °C seawater; varies with T,S), N₂, Ar, CH₄ (supersaturated in some regions), N₂O, H₂, CO, noble gases, volatile organics (DMS, isoprene, halocarbons).

**Sulfur species:** SO₄²⁻ (major anion), HS⁻/S²⁻ (anoxic), DMS, CS₂, thiols, organosulfur.

## 6. Structure and classification

- **Freshwater systems:** lakes (stratified, residence times years–millennia), rivers/streams (flowing, short residence), wetlands (anoxic, high DOC), groundwater (slow, redox gradients).
- **Estuarine/coastal:** salinity gradients, turbidity maxima, sediment–water exchange, eutrophication-prone, hypoxia zones.
- **Open ocean:** pelagic zones (euphotic, mesopelagic, bathypelagic, abyssopelagic); OMZs; deep-sea hydrothermal vents; cold seeps; polar vs. tropical regimes.
- **Water types:** soft vs. hard water (Ca/Mg content); oligotrophic vs. eutrophic; dystrophic (high DOC, low pH, brown water) vs. eutrophic; meromictic (permanently stratified).
- **Sediments:** oxic surficial → suboxic → anoxic (methanic) zones; sandy vs. muddy; carbonate vs. siliceous vs. organic-rich (black shale analog).

## 7. Laws and principles

- **Mass action and equilibrium constants** for acid–base, complexation, solubility.
- **Charge balance and alkalinity conservation.**
- **Le Chatelier:** CO₂ invasion lowers pH; CaCO₃ dissolution consumes H⁺.
- **Henry's law** for gas exchange.
- **Fick's laws** for diffusion (molecular in water, turbulent in mixed layer, sediment pore-water).
- **Arrhenius** for temperature dependence of rates.
- **Beer–Lambert** for light attenuation.
- **Stefan–Boltzmann / radiative balance** for water temperature.
- **Redfield stoichiometry** as organizing principle for nutrient cycling (C:N:P ≈ 106:16:1).
- **Liebig's law of the minimum** for nutrient limitation.
- **Stokes' law** for particle settling.
- **von Kármán / Monin–Obukhov** for surface-layer turbulence (wind-driven gas exchange).

## 8. Thermodynamics

- **Carbonate equilibria:** as above; temperature, salinity, pressure dependence; apparent constants on seawater scale (Dickson & Riley formulations; DOE 1994 Handbook).
- **Metal speciation:** stepwise stability constants; conditional constants for natural waters; competition among ligands (OH⁻, CO₃²⁻, Cl⁻, organic ligands); free-ion activity controls bioavailability.
- **Mineral solubility:** $K_{sp}$ for calcite, aragonite, dolomite, gypsum, Fe/Mn oxides, sulfides (under anoxic conditions metal sulfides extremely insoluble — sequestration).
- **Redox equilibria:** pe–pH diagrams (Pourbaix); O₂/H₂O, NO₃⁻/N₂, MnO₂/Mn²⁺, Fe(OH)₃/Fe²⁺, SO₄²⁻/HS⁻, CO₂/CH₄ couples; pe + pH = pe + pH relation via Nernst equation.
- **Gas solubility:** temperature and salinity dependence of O₂, CO₂, N₂, noble gas solubilities (Weiss compilations).
- **Colloid/particle equilibria:** DLVO theory (Derjaguin–Landau–Verwey–Overbeek) for particle stability; surface complexation models (diffuse layer, triple layer) for metal sorption to oxides/clays.

## 9. Reactions and mechanisms

- **Carbonate reactions:** CO₂ hydration (slow, uncatalyzed; carbonic anhydrase enzyme catalyzes ~10⁷× faster in organisms), calcite/aragonite precipitation/dissolution, dolomitization (CaMg(CO₃)₂ formation, kinetics slow at low T).
- **Nutrient cycling:** nitrification (NH₄⁺ → NO₂⁻ → NO₃⁻, two-step, autotrophic bacteria), denitrification (NO₃⁻ → NO₂⁻ → NO → N₂O → N₂, anaerobic), nitrogen fixation (N₂ → NH₃, diazotrophs), anammox (NH₄⁺ + NO₂⁻ → N₂, anaerobic ammonium oxidation, significant N loss in OMZs), phosphorus sorption/desorption to sediments.
- **Photosynthesis/respiration:** CO₂ + H₂O + light → CH₂O + O₂ (simplified); marine primary production ~50 Pg C yr⁻¹ (order-of-magnitude); Redfield stoichiometry; CaCO₃ production by coccolithophores/foraminifera (carbonate pump) vs. organic carbon pump (soft-tissue pump).
- **Oxidation:** sulfide oxidation (HS⁻ → S⁰ → SO₄²⁻, chemoautotrophs + abiotic), Fe²⁺ oxidation (abiotic slow at neutral pH, microbially accelerated ~10⁵×), Mn²⁺ oxidation, ammonia oxidation (nitrification), methane oxidation (aerobic methanotrophy, anaerobic oxidation of methane — AOM coupled to sulfate reduction).
- **Reduction:** denitrification, sulfate reduction (SO₄²⁻ → H₂S), iron/manganese reduction, methanogenesis (CO₂ + 4H₂ → CH₄ + 2H₂O), acetoclastic methanogenesis.
- **Metal transformations:** mercury methylation (methylmercury production in anoxic sediments by sulfate-reducing/iron-reducing bacteria), arsenic methylation/demethylation, chromium reduction Cr(VI)→Cr(III), uranium reduction U(VI)→U(IV).
- **Contaminant degradation:** hydrolysis (pH-dependent), photolysis (near-surface, CDOM-sensitized), microbial degradation (aerobic/anaerobic), sorption to particles/sediments.

## 10. Structure–property relationships

- **Ionic charge/size → complexation:** small highly-charged cations (Al³⁺, Fe³⁺) strongly hydrolyze and complex; large monovalent (Na⁺, K⁺) weakly complex; divalent transition metals intermediate.
- **Ligand type → metal binding:** carbonate, hydroxide, chloride, sulfate, organic acids (citrate, oxalate), humic substances — different affinity series (Irving–Williams for divalent metals: Mn < Fe < Co < Ni < Cu > Zn).
- **pH → speciation:** acid–base equilibria shift dramatically; metal hydroxide precipitation above pH ~6–8 for Fe/Al; ammonia/ammonium pKa ~9.25; phosphate speciation pKa2 ~7.2.
- **Salinity → complexation:** chloride complexes Ag⁺, Hg²⁺, Cd²⁺ strongly; seawater speciation differs fundamentally from freshwater.
- **Redox → mobility:** Fe²⁺ soluble vs Fe³⁺ insoluble; U(VI) soluble vs U(IV) insoluble; Cr(VI) soluble/toxic vs Cr(III) insoluble/less toxic; As(III) neutral vs As(V) oxyanion (different uptake pathways).
- **Particle size → settling/reactivity:** smaller particles have higher surface area → more sorption; colloids transport metals farther than dissolved ions.
- **Hydrophobicity → partitioning:** Kow for organic contaminants; ionic/ionizable organics behave differently.

## 11. Experimental methods

- **Field sampling:** Niskin bottles on CTD rosettes (depth-discrete water samples); Van Veen/Ponar grabs for sediments; push cores; pore-water peepers/ dialysis samplers; moored sediment traps.
- **In situ sensors:** CTD (conductivity, temperature, depth — salinity proxy); dissolved O₂ optodes; pH sensors; nitrate UV sensors; fluorometers (chlorophyll-a, CDOM); transmissometers (turbidity); pCO₂/pH optodes for ocean acidification.
- **Laboratory analysis:** ion chromatography (major ions), ICP-MS (trace metals), spectrophotometry (nutrients: NO₃⁻ by cadmium reduction, PO₄³⁻ by molybdate blue, Si by silicomolybdate), TOC/TN analyzers, dissolved O₂ by Winkler titration or optode, pH by glass electrode calibrated to NBS/TRIS buffers.
- **Carbonate system:** spectrophotometric pH (indicator dyes), coulometric DIC, pCO₂ equilibration/IR detection, total alkalinity by Gran titration or spectrophotometric, Raman/FTIR for in situ carbonate speciation.
- **Speciation:** voltammetry (labile metal fraction), DGT (diffusive gradients in thin films — time-integrated labile metals), ion-selective electrodes, dialysis/ultrafiltration for size fractions, synchrotron XANES for oxidation state.
- **Radioisotopes:** ¹⁴C (DIC age), ³H (young water), ²²⁶Ra, ²²⁸Ra, ²¹⁰Pb (sedimentation rates), stable isotopes (δ¹³C, δ¹⁸O, δ¹⁵N, δ³⁴S).
- **Sediment analysis:** pore-water extraction (centrifugation, peepers), sequential extraction (BCR scheme for metal fractions), AVS-SEM (acid volatile sulfide vs. simultaneously extracted metals for bioavailability), radiotracer incubations for rates.
- **Microscopy:** SEM-EDS for particles/sediments, epifluorescence for phytoplankton, FlowCam for particle imaging.

## 12. Analytical methods

- **Nutrient analysis:** standard colorimetric methods (Grasshoff, Strickland & Parsons manuals); detection limits ~0.01–0.1 μM for NO₃⁻/PO₄³⁻; intercalibration exercises (e.g., GO-SHIP, CLIVAR).
- **Carbonate parameters:** certified reference materials (CRMs) for alkalinity and DIC (SOP for seawater carbon; Dickson lab CRM batch); uncertainty ~2–4 μmol kg⁻¹ for TA, ~1–2 μmol kg⁻¹ for DIC.
- **Trace metals:** clean-lab protocols (positive-pressure HEPA-filtered air, acid-washed plastics), sub-ppt detection for Cd, Pb; isotope dilution ICP-MS for highest accuracy.
- **QA/QC:** blanks (field, equipment, reagent), duplicates, matrix spikes, reference materials (e.g., seawater CRMs, estuarine CRM), interlaboratory comparisons (e.g., QUASIMEME).
- **Bioavailability assays:** whole-sediment toxicity tests, pore-water toxicity tests, simultaneously extracted metals (SEM)–AVS model, Biotic Ligand Model for metals.

## 13. Quantitative chemistry: worked examples

**Example 1: Carbonate speciation.** Seawater at 25 °C, S=35 with TA = 2300 μmol kg⁻¹, DIC = 2000 μmol kg⁻¹. Using apparent constants pK₁'=5.86, pK₂'=8.92, pK_B=8.60 (borate), pK_W=13.2: solving charge balance + alkalinity yields pH ≈ 8.05–8.10, pCO₂ ≈ 350–400 μatm (unverified exact — depends on constants used; typical surface ocean). As atmospheric CO₂ rises, pCO₂ increases, pH decreases ~0.015–0.02 per decade (approximate rate; varies).

**Example 2: Saturation state.** Surface ocean [Ca²⁺] ≈ 10.3 mmol kg⁻¹, [CO₃²⁻] ≈ 250 μmol kg⁻¹ (typical tropical surface at pH 8.05). $\Omega_{calcite} = (0.0103)(0.00025)/10^{-6.4} = 2.575\times10^{-6}/3.98\times10^{-7} ≈ 6.5$. For aragonite $K_{sp} ≈ 6.6\times10^{-7}$ → Ω ≈ 3.9. (Unverified exact — typical ranges surface: Ω_cal 4–6, Ω_ara 2–4.) Deep Pacific at ~3000 m: [CO₃²⁻] ≈ 100 μmol kg⁻¹ → Ω_ara ≈ 1.6 — approaching undersaturation.

**Example 3: Gas exchange flux (worked carefully).** CO₂ flux $F = k_L (C_{eq} - C_{bulk})$ (mol m⁻² s⁻¹). Take an upwelling-region case: wind speed $u_{10} = 7$ m s⁻¹. The Wanninkhof (1992) steady-wind parameterization gives a CO₂ piston velocity of order $k_L \approx 15$ cm hr⁻¹ $= 15\times10^{-2}/3600 \approx 4.2\times10^{-5}$ m s⁻¹ (order-of-magnitude; formulations vary and cm hr⁻¹ is the common reporting unit). Seawater pCO₂ exceeds atmosphere by ΔpCO₂ ≈ +50 μatm (ocean outgassing). CO₂ solubility $k_H \approx 0.034$ mol L⁻¹ atm⁻¹ at 25 °C (freshwater-scale value; seawater values differ slightly — consult Weiss 1974). ΔC ≈ 50×10⁻⁶ atm × 0.034 mol L⁻¹ atm⁻¹ × 1025 kg m⁻³ /1000 L m⁻³ ≈ 1.7 μmol kg⁻¹ ≈ 1.7 mmol m⁻³ = 1.7×10⁻³ mol m⁻³. With $k_L = 4.2\times10^{-5}$ m s⁻¹, $F = 4.2\times10^{-5} \times 1.7\times10^{-3} = 7.1\times10^{-8}$ mol m⁻² s⁻¹. Annualized: $7.1\times10^{-8} \times 3.15\times10^7 \times 12$ ≈ 27 g C m⁻² yr⁻¹ ≈ 2.3 mol C m⁻² yr⁻¹ — consistent with observed upwelling-region flux magnitudes (Takahashi et al. climatologies show peak fluxes of order a few mol C m⁻² yr⁻¹). Note the sensitivity: a factor-of-two error in $k_L$ or ΔpCO₂ changes the flux by the same factor; global-mean air–sea CO₂ flux is ~2–3 Pg C yr⁻¹ over ~3.6×10¹⁴ m² of ocean, i.e., only ~0.6 mol C m⁻² yr⁻¹ on average.

**Example 4: Nitrification kinetics.** NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O (overall; two steps). First-order rate in oxic sediment ~0.1–10 d⁻¹ depending on temperature and microbial activity (unverified range — site-specific).

**Example 5: Sedimentation rate from ²¹⁰Pb.** Excess ²¹⁰Pb activity decreases with depth: A(z) = A₀ e^{-λz/w} where w = mass accumulation rate (g cm⁻² yr⁻¹), λ = ln2/22.3 yr. If A halves over 5 cm and dry bulk density 1.5 g cm⁻³: w = λ × (5 cm × 1.5 g/cm³) / ln2 = (0.0311 yr⁻¹)(7.5 g cm⁻²)/0.693 ≈ 0.34 g cm⁻² yr⁻¹ ≈ 2.3 mm yr⁻¹ linear rate. (Illustrative calculation.)

## 14. Advanced models

- **1-D/2-D/3-D hydrodynamic models:** Princeton Ocean Model, ROMS, FVCOM (coastal), DELFT3D, TELEMAC — coupled with biogeochemistry.
- **Biogeochemical models:** NPZD models (Nutrient–Phytoplankton–Zooplankton–Detritus), PISCES (IPSL), BEC (BEC), COBALT (GFDL), MOPS — simulate nutrients, carbon, oxygen, plankton.
- **Ecosystem models:** size-structured plankton models, trait-based, individual-based (IBMs).
- **Sediment diagenetic models:** OMEXDIA, MEDIA, early diagenetic reaction-transport models coupling diffusion, advection, bioturbation, and multi-step redox.
- **Speciation codes:** PHREEQC, Visual MINTEQ, WHAM, MINEQL for aqueous speciation; surface complexation models for particle–water interactions.
- **Machine learning:** emulators for biogeochemical models, remote-sensing chlorophyll algorithms, harmful algal bloom forecasting.

## 15. Applications

- **Water-quality management:** nutrient criteria, TMDLs (total maximum daily loads), eutrophication control (detergent phosphate bans, agricultural nutrient management, constructed wetlands).
- **Drinking-water treatment:** see D080 — but source-water chemistry (carbonate, natural organic matter, disinfection byproducts) overlaps.
- **Fisheries/ocean management:** primary production models, fishery stock assessment, marine protected areas, harmful algal bloom monitoring.
- **Ocean acidification adaptation:** shellfish hatchery monitoring, selective breeding for resilience, local CO₂ vent studies as analogs.
- **Contaminant monitoring:** priority substances (EU Water Framework Directive), microplastics monitoring, emerging contaminant surveillance.
- **Carbon sequestration:** ocean alkalinity enhancement research, blue carbon accounting (mangroves, seagrass, salt marshes), coastal blue carbon projects.
- **Maritime/industrial:** ballast-water treatment, antifouling (tributyltin phase-out under AFS Convention), offshore discharges.

## 16. Safety and toxicity

- **Natural toxins:** harmful algal blooms (dinoflagellates: saxitoxin, okadaic acid; diatoms: domoic acid), cyanobacteria (microcystin, cylindrospermopsin, anatoxin), marine biotoxins (ciguatera, scombroid, tetrodotoxin).
- **Chemical hazards:** heavy metals (Hg, Pb, Cd, As), organochlorines (PCBs, DDT), PFAS, pharmaceutical residues, microplastics.
- **Exposure routes:** ingestion (drinking water, seafood), dermal (recreational), inhalation (aerosols near coastlines, spray).
- **Vulnerable populations:** subsistence fishers, coastal communities, infants (formula reconstitution with tap water), immunocompromised.
- **Safety practices:** water-quality advisories, fish consumption advisories, beach closures during blooms, drinking-water treatment (filtration, disinfection, advanced processes for emerging contaminants).

## 17. Frontier research

- **Ocean deoxygenation:** expanding OMZs, coastal hypoxia, feedbacks on nutrient cycling and greenhouse gas emissions (N₂O from denitrification).
- **Ocean acidification:** aragonite/calcite saturation horizon shoaling, organismal responses (shell dissolution, behavioral changes), ecosystem-level effects, adaptation potential.
- **Marine heatwaves:** increasing frequency/intensity; coral bleaching thresholds; regime shifts in ecosystems; chemical consequences (nutrient cycling disruption).
- **Microplastics/nanoplastics:** analytical methods for small particles (<1 μm), environmental concentrations, toxicological mechanisms, bioaccumulation vs. biomagnification debates.
- **Emerging contaminants:** PFAS in ocean and seafood, pharmaceutical transformation products, illicit drug residues, UV filters.
- **Anammox discovery and significance:** anaerobic ammonium oxidation contributes ~30–50% of oceanic N loss (unverified range — varies by region); key in OMZs.
- **Hydrothermal vents and extreme environments:** chemosynthetic ecosystems, extremophile biochemistry, metal sulfide precipitation, possible origins of life relevance.
- **Deep-sea mining impacts:** polymetallic nodules, cobalt-rich crusts — sediment plumes, ecosystem disturbance, chemical release; regulatory frameworks developing.
- **Mercury methylation:** controls on CH₃Hg production (sulfate, iron, organic matter, microbial community); climate-change effects on methylation.

## 18. Cross-disciplinary connections

- **D041 Environmental Chemistry:** contaminant fate, multimedia models, remediation.
- **D042 Geochemistry/Cosmochemistry:** ocean chemistry over geological time, paleooceanography, carbon cycle.
- **D043 Atmospheric Chemistry:** air–sea gas exchange, aerosol deposition, climate forcing.
- **D045 Nuclear/Radiochemistry:** radionuclide ocean transport (Fukushima), naturally occurring radionuclides.
- **D031 Biochemistry:** marine biochemistry, photosynthesis, enzyme catalysis (carbonic anhydrase).
- **D080 Water Chemistry/Wastewater:** treatment chemistry, disinfection, drinking water.
- **D033 Medicinal Chemistry:** pharmaceutical fate, drug–environment interactions.
- **D005 Chemical Equilibrium:** carbonate equilibria, complexation, speciation.
- **D067/D068 Metal Chemistry:** metal speciation, redox, complexation.

## 19. Carbonate-system calculations and ecosystem flux budgets (v0.2 deepening)

### 19.1 Full carbonate-system worked example: TA + DIC → pH → pCO₂ → Ω

This is the flagship calculation of marine chemistry; every ocean CO₂-climate statement rests on it. Take seawater at T = 25 °C, S = 35 with **TA = 2300 μmol kg⁻¹** and **DIC = 1950 μmol kg⁻¹**. Use DOE-1994 apparent constants on the seawater scale: pK₁' = 5.847, pK₂' = 8.966, pK_B = 8.598, pK_W = 13.217, total boron B_T ≈ 416 μmol kg⁻¹ (indicative values; operational work uses CO2SYS/MOCSY which include sulfate, fluoride, phosphate contributions — this worked example retains only the dominant carbonate–borate–water terms, which carry >99% of alkalinity here).

DIC speciation as a function of h = [H⁺] with D = h² + K₁'h + K₁'K₂':

$$ [CO_2^*] = \mathrm{DIC}\,\frac{h^2}{D},\quad [HCO_3^-] = \mathrm{DIC}\,\frac{K_1'h}{D},\quad [CO_3^{2-}] = \mathrm{DIC}\,\frac{K_1'K_2'}{D} $$

Alkalinity (carbonate + borate + water terms):

$$ \mathrm{TA} = [HCO_3^-] + 2[CO_3^{2-}] + B_T\frac{K_B}{K_B + h} + \frac{K_W}{h} - h $$

Iterate: first guess pH = 8.05 (h = 8.9 × 10⁻⁹ mol kg⁻¹). Then D ≈ 1.43 × 10⁻¹⁴, giving [HCO₃⁻] ≈ 0.885·DIC ≈ 1726, [CO₃²⁻] ≈ 0.107·DIC ≈ 209, [CO₂*] ≈ 0.0055·DIC ≈ 11 μmol kg⁻¹. Borate term = 416 × 2.53e-9/(2.53e-9 + 8.9e-9) ≈ 92 μmol kg⁻¹; OH⁻ term ≈ 6.7; H⁺ negligible. TA_calc ≈ 1726 + 418 + 92 + 6.7 ≈ 2243 — below target 2300, so raise pH. At pH ≈ 8.09–8.10 the carbonate alkalinity terms shift enough to close the balance (each +0.01 pH adds roughly ~10–15 μmol kg⁻¹ TA near this point). Converged result (illustrative): **pH ≈ 8.09, [HCO₃⁻] ≈ 1700, [CO₃²⁻] ≈ 235, [CO₂*] ≈ 10 μmol kg⁻¹**.

pCO₂ follows from [CO₂*] = K_H·pCO₂ with K_H ≈ 0.028 mol kg⁻¹ atm⁻¹ (25 °C, S = 35, Weiss 1974 scale; indicative): pCO₂ ≈ 10 × 10⁻⁶ / 0.028 ≈ **3.6 × 10⁻⁴ atm ≈ 360 μatm** — near atmospheric equilibrium (~420 μatm), consistent with this water mass being roughly in gas–exchange equilibrium or slightly undersaturated.

Saturation states with [Ca²⁺] ≈ 10.28 mmol kg⁻¹ and apparent solubility products (seawater scale): K_sp(calcite) ≈ 4.4 × 10⁻⁷, K_sp(aragonite) ≈ 6.7 × 10⁻⁷ mol² kg⁻² (indicative; formulations vary — consult Lueker et al. 2000 / DOE handbook):

$$ \Omega_{cal} = \frac{0.01028 \times 235\times10^{-6}}{4.4\times10^{-7}} \approx 5.5,\qquad \Omega_{ara} = \frac{0.01028 \times 235\times10^{-6}}{6.7\times10^{-7}} \approx 3.6 $$

Both supersaturated — typical tropical/subtropical surface values. The same calculation at depth (warmer→colder, higher DIC, lower pH ~7.8, [CO₃²⁻] ~100 μmol kg⁻¹) gives Ω_ara ≈ 1.6 and undersaturation for aragonite below the saturation horizon (~few hundred m in the Pacific) — the chemical basis of ocean acidification impacts on deep-dwelling pteropods and cold-water corals.

**Revelle factor.** γ_DIC = (∂ln pCO₂/∂ln DIC)|_TA quantifies buffer capacity: how much pCO₂ rises per fractional DIC increase at constant alkalinity. For typical surface seawater γ ≈ 9–10 (canonical value ~9–10; cold high-latitude waters reach 12–15). Practically: a 10 μmol kg⁻¹ DIC increase at TA = 2300 raises pCO₂ by roughly γ·(ΔDIC/DIC) ≈ 9 × (10/1950) ≈ 4.6% ≈ +16 μatm — the sensitivity underlying every ocean-uptake estimate.

### 19.2 Ocean carbon reservoir and flux budget

Reservoirs: atmosphere ~870 PgC (see D041 §19); ocean DIC ~3.7 × 10⁴ PgC (order-of-magnitude; deep ocean holds the majority); terrestrial biosphere + soils ~2 × 10³ PgC; sediments/lithosphere much larger on long timescales. Fluxes: gross air–sea CO₂ exchange ~ several tens of PgC yr⁻¹ in each direction; net ocean uptake ~2.5–3 PgC yr⁻¹ against anthropogenic emissions ~10–12 PgC yr⁻¹ (D041 §19). Ocean water residence time ~3 × 10³ yr; the *perturbation* lifetime of anthropogenic CO₂ absorbed by the ocean is centuries to millennia because carbonate buffering (γ ~ 9–15) and slow deep mixing limit how much additional DIC the surface ocean can hold per unit pCO₂ rise.

### 19.3 Worked example — biological pump vs. carbonate counter-pump

Two pumps operate in opposite directions for CO₂:

- **Soft-tissue pump:** photosynthesis fixes CO₂ into organic matter that sinks and is respired at depth — net CO₂ drawdown. Global export production ~6–10 PgC yr⁻¹ (indicative; satellite+float estimates cluster ~6–8).
- **Carbonate pump:** Ca²⁺ + 2HCO₃⁻ → CaCO₃ + CO₂ + H₂O (shell formation) releases CO₂ — a *counter*-pump proportional to CaCO₃ export (~0.5–0.7 PgC yr⁻¹ CaCO₃-C; rain ratio CaCO₃-C : POC ~0.06–0.1 regionally variable).

Net biological drawdown ≈ organic export − carbonate counter-flux ≈ 8 − ~0.8 ≈ **~7 PgC yr⁻¹** order-of-magnitude — but this gross pump is nearly balanced by upwelling return of DIC; what matters for atmospheric CO₂ is the *residual* fraction of exported carbon that reaches the deep sea/ sediments on >100 yr timescales (~a few tenths of PgC yr⁻¹), which is why the biological pump's climate efficacy is debated.

### 19.4 Worked example — Redfield stoichiometry and new production

The Redfield ratio C:N:P ≈ 106:16:1 (molar; C:N:P = 106:16:1) describes average plankton biomass. Given measured nutrient drawdown in a euphotic column: ΔNO₃⁻ = 12 μM, ΔPO₄³⁻ = 0.75 μM, ΔSi(OH)₄ = 8 μM (illustrative spring bloom). Check ratios: N:P = 16.0 (exactly Redfield), Si:N = 0.67 (Si-depleted relative to diatom needs ~1:1 Si:N → possible Si limitation for diatoms). Estimated carbon fixation (new production) = 106 × ΔPO₄ = 106 × 0.75 ≈ **80 μM C** drawn down — the basis of oxygen-based and nutrient-based productivity estimates. If observed O₂ supersaturation implies less, the difference flags either N-fixation inputs, DON sources, or non-Redfield stoichiometry (flexible C:N:P is now documented — Redfield is a mean, not a law).

### 19.5 Worked example — hypoxia oxygen demand

Respiration oxidizes organic matter: simplified (CH₂O)₁₀₆(NH₃)₁₆H₃PO₄ + 138 O₂ → 106 CO₂ + 16 HNO₃ + H₃PO₄ + 122 H₂O (Redfield O₂:C ≈ 138:106). A bloom depositing 50 μM C-equivalent organic matter to the bottom consumes 50 × (138/106) ≈ **65 μM O₂**. If bottom-water O₂ is ~200 μM (air-saturated ~250–280 μM at 10 °C), respiration alone consumes ~30%; add sulfide oxidation, Mn/Fe reduction competition, and continued settling — coastal dead zones (Gulf of Mexico, Baltic) form when stratification prevents reaeration on timescales shorter than the oxygen inventory (~weeks). This is the quantitative skeleton of eutrophication → hypoxia.

### 19.6 Worked example — pore-water diffusive flux (Fick's law)

Ammonium produced by sediment organic-matter remineralization diffuses upward: J = −D_s·(dC/dz). Take D_s ≈ 5 × 10⁻⁶ cm² s⁻¹ (tortuosity-reduced from molecular ~1 × 10⁻⁵; indicative), gradient = 100 μM over 5 cm = 10⁻⁷ mol cm⁻³ / 5 cm = 2 × 10⁻⁸ mol cm⁻⁴:

$$ J = 5\times10^{-6} \times 2\times10^{-8} = 1\times10^{-13}\ \text{mol cm}^{-2}\text{s}^{-1} $$

Annualized: ×3.15 × 10⁷ s yr⁻¹ ≈ 3.2 × 10⁻⁶ mol cm⁻² yr⁻¹ = **0.031 mol m⁻² yr⁻¹ ≈ 0.44 g N m⁻² yr⁻¹** — a reasonable magnitude for diffusive NH₄⁺ efflux from productive sediments (bioturbation typically enhances effective D by 2–10×, irrigation adds advective transport — real fluxes are measured with chambers/peepers, not calculated, but this bounds the diffusive component).

### 19.7 Nitrogen-cycle loss budget: anammox vs. denitrification

OMZ nitrogen loss proceeds by two pathways: denitrification (NO₃⁻ → NO₂⁻ → NO → N₂O → N₂, ~5 electron-transfer steps, consumes organic matter) and anammox (NH₄⁺ + NO₂⁻ → N₂ + 2H₂O — check: N 2=2, H 4=4, O 2=2, charge +1−1=0 ✓). Anammox accounts for ~30–50% of oceanic fixed-N loss (indicative; varies by OMZ), is favored by high NH₄⁺/NO₂⁻ and low organic flux, and produces N₂O as a minor byproduct. The combined N-loss budget must balance N inputs (N₂ fixation ~100–200 TgN yr⁻¹ + riverine ~40–50 + atmospheric deposition ~30–40) — the imbalance or closure is a live research question (indicative fluxes; cf. fixed-N budget literature).

### 19.8 Gas-exchange and oxygen solubility check

DO saturation at 25 °C, S = 35 is ≈ 6.6 mg L⁻¹ (~205 μM; Weiss solubility — indicative). Warmer water holds less: the temperature dependence is roughly exponential, ~1.5–2% per °C near 25 °C. A 3 °C warming of surface water lowers DO saturation ~5% (~10 μM) — a small chemical effect that compounds with stratification-driven ventilation loss to produce deoxygenation trends (observed ~2% decline in ocean O₂ inventory since mid-20th century, indicative).

### 19.9 Integrated problems (answers in brief)

1. **DIC perturbation.** Add 100 μmol kg⁻¹ DIC at TA = 2300, S = 35, 25 °C. With γ ≈ 9.5, Δln pCO₂ ≈ 9.5 × 100/1950 ≈ 0.49 → pCO₂ rises ~63%: from ~360 to ~585 μatm; pH drops ~0.2 units ([H⁺] scales roughly with the carbonate alkalinity shift — solve iteratively or via CO2SYS). This is the local expression of ocean acidification.
2. **Ω at depth.** Deep Pacific: T = 2 °C, pH ≈ 7.8, [CO₃²⁻] ≈ 100 μmol kg⁻¹, [Ca²⁺] ≈ 10.3 mmol kg⁻¹ → Ω_ara ≈ (0.0103 × 1e-4)/6.7e-7 ≈ 1.5 — near/below saturation; cold deep water is the first to go corrosive.
3. **Sediment retention.** If diffusive NH₄⁺ efflux is 0.44 g N m⁻² yr⁻¹ over a 10 km² eutrophic lake, annual benthic N return ≈ 44 kg N — small vs. water-column inventory but critical for internal loading feedbacks.

## 20. Marine biogeochemistry: process detail (v0.3 expansion)

§19 quantified the carbon pump and Redfield budgets; this section develops the element-cycle mechanisms — nitrogen transformations, the oxygen minimum zone budget, particle export and remineralization profiles, the silica and sulfur cycles, and coastal stoichiometry — that connect the chemical speciation of §§5–§10 to ecosystem function.

### 20.1 The marine nitrogen cycle: reaction network

Marine fixed nitrogen ("fixed N" = NO₃⁻ + NO₂⁻ + NH₄⁺ + organic N) is created, recycled, and destroyed by five process families:

**N₂ fixation.** Diazotrophs (Trichodesmium in warm oligotrophic gyres, UCYN-A unicellular cyanobacteria, heterotrophic bacteria) reduce N₂ to NH₃:

$$ \mathrm{N_2} + 8\,\mathrm{H^+} + 8\,\mathrm{e^-} \rightarrow 2\,\mathrm{NH_3} + \mathrm{H_2} \quad \text{(net; nitrogenase: } \mathrm{N_2} + 8\mathrm{H^+} + 8\mathrm{e^-} + 16\mathrm{ATP} \rightarrow 2\mathrm{NH_3} + \mathrm{H_2} + 16\mathrm{ADP} \text{ per N}_2\text{)} \tag{EQN-D044-20}$$

Global oceanic N₂ fixation ~100–200 TgN yr⁻¹ (highly uncertain — the largest single uncertainty in the marine N budget; indicated range spans factors of ~2). Fixation is energetically expensive (~16 ATP per N₂ → 2 NH₃, i.e., ~8 ATP per N fixed; nitrogenase also evolves obligatory H₂, ~25% of electron flux wasted — flagged as approximate stoichiometry). Fe and P availability gate where fixation occurs — hence Trichodesmium blooms in Fe-limited tropical gyres.

**Nitrification** (NH₄⁺ → NO₂⁻ → NO₃⁻), two separate organisms:

$$ \mathrm{NH_4^+} + \tfrac{3}{2}\mathrm{O_2} \rightarrow \mathrm{NO_2^-} + 2\,\mathrm{H^+} + \mathrm{H_2O} \tag{EQN-D044-21}$$

$$ \mathrm{NO_2^-} + \tfrac{1}{2}\mathrm{O_2} \rightarrow \mathrm{NO_3^-} \tag{EQN-D044-22}$$

(21 check: LHS N1 H4 O3 charge +1; RHS NO₂⁻ + 2H⁺ + H₂O → N1, O3, H4, charge −1+2 = +1 ✓. 22: N1 O3, charge −1 both ✓.) Nitrosomonas oxidizes NH₄⁺→NO₂⁻; Nitrobacter/Nitrospira oxidizes NO₂⁻→NO₃⁻. Both are chemolithoautotrophs fixing CO₂ via the Calvin cycle — nitrification *produces* organic matter (new production) in the sunlit ocean, a subtlety missed by simple stoichiometric budgets. Nitrification consumes O₂ (2 mol per mol NH₄⁺→NO₃⁻) and releases 2 H⁺ — a local acidification/nitrification-acidification coupling relevant in coastal upwelling systems.

**Denitrification** — the stepwise respiratory reduction of nitrate when O₂ is absent:

NO₃⁻ → NO₂⁻ → NO → N₂O → N₂, with NO₃⁻ as terminal electron acceptor. Net with organic matter as donor (CH₂O):

$$ 5\,\mathrm{CH_2O} + 4\,\mathrm{NO_3^-} + 4\,\mathrm{H^+} \rightarrow 2\,\mathrm{N_2} + 5\,\mathrm{CO_2} + 7\,\mathrm{H_2O} \tag{EQN-D044-23}$$

Check: C 5=5, H LHS 10+4=14 = RHS 14, O LHS 5+12=17 = RHS 10+7=17, N 4=4, charge LHS −4+4=0 = RHS 0 ✓. Note N₂O is an obligate intermediate (~1–10% of N flux leaks as N₂O — the oceanic N₂O source that matters for climate; D043). Denitrification removes fixed N permanently to N₂ — the primary N-loss pathway in sediments and OMZs.

**Anammox** (anaerobic ammonium oxidation, discovered 1995 — Brocadia, Scalindua, Kuenenia): NH₄⁺ + NO₂⁻ → N₂ + 2H₂O (already given §19.7; check: N 2=2, H 4=4, O 2=2, charge 0 ✓). Anammox bacteria oxidize NH₄⁺ with NO₂⁻ as electron acceptor, fixing CO₂ — they are autotrophs too. Anammox is favored by high NH₄⁺/NO₂⁻ ratios, low organic flux, and warm temperatures; it accounts for ~30–50% of oceanic N loss, concentrated in OMZs and sedimentary zones (§20.2). Anammox produces N₂O only as minor byproduct (~0.1% of N flux — much less than denitrification).

**Assimilation and regeneration.** Phytoplankton take up NO₃⁻/NH₄⁺ preferentially (NH₄⁺ first — energy saving: NH₄⁺ assimilation needs no nitrate reductase); zooplankton excrete NH₄⁺ (regeneration loop); sinking particles carry organic N to depth where heterotrophic remineralization releases NH₄⁺, which is re-nitrified or denitrified depending on O₂.

### 20.2 Oxygen minimum zones: the N-loss budget

OMZs (e.g., eastern tropical Pacific, Arabian Sea, Benguela) are the ocean's N₂ factories. Their biogeochemistry:

- **O₂ budget:** OMZs form where high export production + weak ventilation → respiration consumes O₂ faster than resupply. O₂ is consumed by aerobic remineralization (138 O₂ per 106 C — Redfield O:C, §19.5), nitrification, and reoxidation of reduced species (NH₄⁺, H₂S, Fe²⁺, Mn²⁺) diffusing up from below — a "reoxidation ladder" that keeps the OMZ core anoxic while consuming oxidants.
- **N-loss partitioning:** within OMZs, denitrification and anammox partition by organic-flux regime. High organic flux → denitrifiers dominate (more NO₂⁻/NO₃⁻ supply, more O₂ demand); low flux → anammox dominates (NH₄⁺ accumulates, NO₂⁻ from partial nitrification available). The measured partitioning (~50:50 globally, regionally variable — indicative) is diagnosed by N₂O yield and by the stoichiometry of N₂ production vs. organic-C consumption.
- **N₂O:** denitrification leaks N₂O; anammox barely does. OMZ N₂O maxima are thus denitrification signatures; oceanic N₂O ~3–5 TgN yr⁻¹ emission (indicative) makes the ocean ~30–40% of global N₂O sources.
- **Fe and P coupling:** OMZ waters carry Fe²⁺ from sediment reduction; upon reoxygenation Fe oxidizes and scavenges phosphate — a P-removal mechanism that couples N loss to P availability (feedback on Redfield ratios; active research area, flagged).

### 20.3 Export production and remineralization profiles

Sinking organic matter is not uniformly remineralized — its flux decreases with depth following empirical power laws (Martin curve, flagged as approximate):

$$ F(z) = F_{z_0}\left(\frac{z}{z_0}\right)^{-b}, \quad b \approx 0.7-1.2 \tag{EQN-D044-24}$$

For export production at 100 m of ~6–10 PgC yr⁻¹ globally (§19.3), the flux reaching 1000 m is ~10–20%, 3000 m ~3–8%, and the seafloor ~1–5% (indicative; the deep-ocean "remineralization length" is the critical but uncertain parameter for carbon sequestration). Mechanisms: (i) heterotrophic grazing in the mesopelagic (most organic matter is eaten, not respired to CO₂ directly); (ii) microbial solubilization of labile compounds; (iii) ballast minerals (CaCO₃, opal, dust) protect a fraction of organic carbon from degradation — the "ballast hypothesis" links CaCO₃ export (carbonate pump) to enhanced POC burial efficiency; (iv) anoxic deep basins preserve more organic matter.

Consequences: deep-water DIC is older (radiocarbon ages 500–2000 yr in the deep Pacific — indicative), O₂ minimum depths mark where respiration has stripped oxygen, and the efficiency of the biological pump depends on the *depth* of remineralization, not just surface export — the key uncertainty for ocean carbon uptake under warming (warmer surface → shallower remineralation → less sequestration; positive feedback, flagged).

### 20.4 The silica cycle

- **Uptake:** diatoms require Si(OH)₄ for frustule (opal) formation; Si:C uptake ratio ~1:1 molar in diatoms vs. ~0.03 for other phytoplankton — Si is the diatom-specific nutrient. Silicic acid uptake uses SIT transporters (Na⁺-coupled).
- **Dissolution:** opal dissolves congruently: SiO₂(amorphous) + 2H₂O → Si(OH)₄ (check: Si1 O4 H4 both sides ✓). Dissolution is kinetically slow at cold deep-sea temperatures (activation energy high) but accelerated by bacterial colonization and high pH — opal preservation is thus temperature-sensitive, which is why silica is a paleoproductivity proxy.
- **Si:N:P ratios:** the canonical Redfield ratios are C:N:P ≈ 106:16:1, with Si commonly added as Si:N:P ≈ 16:16:1 in diatom-dominated systems (Si:C ≈ 1 mol/mol in diatoms vs. ≪1 in other phytoplankton — flagged: Si stoichiometry is regional and flexible, Redfield is a mean not a law). Deviations diagnose nutrient limitation: high Si:N drawdown → diatom bloom; low Si:N in subtropical gyres → non-diatom communities.
- **Climate link:** diatoms export carbon efficiently (dense frustules sink fast); Si availability thus indirectly affects carbon export efficiency — a coupling now studied in Southern Ocean iron fertilization experiments (SOFeX etc.).

### 20.5 The marine sulfur cycle and the CLAW hypothesis status

- **DMS production:** phytoplankton (especially haptophytes like Emiliania huxleyi) release dimethylsulfoniopropionate (DMSP, (CH₃)₂S⁺CH₂CH₂COO⁻) as osmolyte/antioxidant; DMSP lyase cleaves it to DMS (CH₃SCH₃) + acrylate. Grazing and viral lysis release DMS — hence DMS blooms track grazing pressure, not just biomass.
- **DMS oxidation:** OH (daytime) → CH₃SO₃H (MSA) → SO₂ → sulfate aerosol; NO₃/BrO nighttime oxidation also contributes. ~70–90% of DMS becomes sulfate aerosol (indicative).
- **CLAW hypothesis status:** the original proposal (Charlson, Lovelock, Andreae, Warren 1987) that DMS→CCN→cloud albedo forms a negative feedback on warming is **not supported as a strong feedback** — subsequent measurements show only ~1–5% of marine aerosol particles are CCN-active from DMS oxidation (most CCN are sea salt and accumulation-mode sulfate from other sources), and the albedo response is weak (flagged; status: weak/unproven feedback). DMS remains climatically important through aerosol *number* and through its oxidation products' radiative properties.
- **Sedimentary sulfur:** sulfate reduction couples organic-matter oxidation to sulfate as terminal electron acceptor. With CH₂O as the electron donor and products written at seawater pH (HS⁻/HCO₃⁻ dominant):

$$ \mathrm{SO_4^{2-}} + 2\,\mathrm{CH_2O} \rightarrow \mathrm{HS^-} + 2\,\mathrm{HCO_3^-} + \mathrm{H^+} \tag{EQN-D044-25}$$

Check: S 1=1, C 2=2, O 6=6, H 4 = 1+2+1, charge LHS −2, RHS −1−2+1 = −2 ✓. Equivalent CO₂ form: SO₄²⁻ + 2CH₂O + H⁺ → HS⁻ + 2CO₂ + 2H₂O (also balanced). Net effect on alkalinity is positive (~+2 eq per SO₄²⁻ reduced — the basis of the alkalinity–sulfur cycle coupling in §8). Sulfide then partitions: stays as FeS/pyrite in sediments, oxidizes at the oxic boundary (reoxidation consumes O₂ — feeding the OMZ reoxidation ladder, §20.2), or diffuses up and is oxidized by O₂ or NO₃⁻ (sulfide-driven denitrification). H₂S toxicity in fish kills and "sulfur eruptions" are consequences of rapid sulfide oxidation events.

### 20.6 Coastal N:P stoichiometry and eutrophication chemistry

- **N:P ratios:** Redfield N:P = 16; river inputs often N:P ≈ 20–40 (N-enriched by fertilizer/agriculture) → P limitation dominates coastal eutrophication (P is the control nutrient in most estuaries despite N being the larger flux). Where N:P < ~10 (e.g., some upwelling systems), N limitation occurs and N₂ fixation blooms (Trichodesmium) fill the gap.
- **Ammonium vs nitrate uptake:** NH₄⁺ uptake suppresses nitrate reductase and NO₃⁻ assimilation → less NO₂⁻/NO₃⁻ available for anammox/denitrification → less N loss; high NH₄⁺ river input can therefore *reduce* the efficiency of the coastal N filter.
- **Hypoxia stoichiometry revisited:** §19.5 used 138 O₂/106 C; real sediment oxygen demand also includes reoxidation of NH₄⁺→NO₃⁻ (2 O₂ per NH₄⁺) and sulfide — total BOD exceeds the Redfield carbon-only term by ~20–40% in eutrophic sediments (indicative).

### 20.7 Worked example — N-loss partitioning in an OMZ

An OMZ column exports 100 mmol N m⁻² d⁻¹ of sinking organic N to the OMZ core ("N loss" here means mmol of fixed N atoms converted to N₂ per m² per day — the standard convention in OMZ literature). N₂O is produced almost entirely by denitrification (anammox yields ~0.1% N₂O vs. denitrification ~1–3% of its N flux — flagged, regionally variable). Given a measured N₂O flux of 0.8 mmol N m⁻² d⁻¹ and a denitrification N₂O yield of 2% (mid-range OMZ value): f_denit = 0.8/0.02 = 40 mmol N m⁻² d⁻¹, leaving f_anammox = 60 − 40 = 20 mmol N m⁻² d⁻¹ → ~67% denitrification / ~33% anammox partitioning. Consistency check: if the N₂O yield were 1%, f_denit would need 80 > total loss — impossible, so a yield ≥ ~1.3% is *required* by the data, which is itself a diagnostic constraint. This is how OMZ studies use N₂O as a denitrification tracer; the definitive partitioning method is N₂O isotopocule analysis (¹⁵N–¹⁵N–O vs. ¹⁵N–¹⁴N–O site preference cleanly separates the two pathways — flagged as an advanced technique).

### 20.8 Worked example — remineralization length and sequestration

Using EQN-D044-24 with b = 1.0 and F₁₀₀ = 8 PgC yr⁻¹: flux at 1000 m = 8×(10)^(−1) = 0.8 PgC yr⁻¹; at 3000 m = 8×(30)^(−1) ≈ 0.27 PgC yr⁻¹; seafloor (~4000 m avg) ≈ 0.2 PgC yr⁻¹. If warming shoals the remineralization profile — i.e., warms the mesopelagic so respiration completes shallower — model studies suggest deep flux could decline ~10–20% per °C (highly uncertain, flagged): a 2 °C warming could reduce deep export by ~0.05–0.2 PgC yr⁻¹, comparable to the uncertainty of the entire ocean carbon sink. This is why the biological pump's climate feedback remains a first-order unknown.

### 20.9 Worked example — conservative mixing in an estuary

In a salt-wedge or well-mixed estuary, a truly conservative solute follows linear mixing between river and ocean endmembers. For dissolved silicate: river endmember Si(OH)₄ = 80 µM at S = 0; oceanic endmember = 5 µM at S = 32 → predicted Si(S) = 80 − (75/32)·S ≈ 80 − 2.34·S µM. At mid-estuary salinity S = 16, conservative prediction = 42.6 µM. If field measurement gives 55 µM, the +12.4 µM excess signals a non-conservative source — desorption from suspended particles, regeneration from sinking biogenic silica, or a benthic flux — and its magnitude quantifies the internal cycling rate. This is the foundation of estuarine mass-balance studies: any deviation from the mixing line is a measured reaction/flux term. The same construction applied to nitrate typically shows *deficit* below the mixing line (denitrification in sediments and turbidity maxima), while phosphate often shows excess (desorption from anoxic sediments releasing adsorbed PO₄²⁻). The method is deliberately simple — it does not require knowing reaction kinetics, only that salinity is a conservative tracer of water-mass mixing.

### 20.10 Worked example — conditional speciation and the free-ion fraction

For a trace metal M with a 1:1 complexing ligand L (conditional stability constant K' = [ML]/([M'][L']) ≈ 10⁸ L mol⁻¹, where M′ and L′ denote all non-complexed forms), the fraction of metal present as the free/complexable pool M′ is governed by the side-reaction coefficient α_M = 1 + K'[L']. With ligand excess [L'] = 10 µM = 10⁻⁵ mol L⁻¹: K'[L'] = 10⁸ × 10⁻⁵ = 10³ → α_M ≈ 1001 → free-ion fraction = 1/α_M ≈ **10⁻³** — only 0.1% of total metal is in the bioavailable pool. This is the quantitative basis of the free-ion activity model (FIAM) and its biochemical successor, the biotic ligand model (BLM): toxicity tracks free ion activity, not total concentration. The same arithmetic explains EDTA chelation therapy: for Cu²⁺–EDTA with log β ≈ 18.3 and µM-scale ligand excess, α is astronomically large and free Cu²⁺ is driven to ~10⁻¹⁸ M — which is why EDTA is both a lifesaving antidote for lead poisoning and an environmental concern (it mobilizes otherwise immobile metals). Caveats flagged: conditional constants fold pH, ionic strength, and competing ligands into K', so α_M must be recomputed for each water chemistry; in seawater the dominant Cu ligand is dissolved organic matter with effective K' ~10¹³–10¹⁵, reducing free Cu²⁺ to ~10⁻¹⁴–10⁻¹⁶ M — explaining why open-ocean copper is biologically scarce despite µM total concentrations.

### 20.11 Worked example — benthic diffusive flux of phosphate

Solute exchange across the sediment–water interface is driven by the concentration gradient in the diffusive boundary layer and upper sediment. Using Fick's law in sedimentary form J = −φ·D_s·(dC/dz), with porosity φ ≈ 0.8, tortuosity-corrected D_s ≈ D₀/θ² ≈ 5 × 10⁻¹⁰ m² s⁻¹ for phosphate (D₀ ≈ 8 × 10⁻¹⁰, flagged): suppose bottom-water PO₄–P = 1.0 µM and porewater at 5 cm depth = 20 µM (a typical coastal summer profile where anaerobic remineralization + desorption enrich the sediment). Gradient dC/dz = (20 − 1) µM / 0.05 m = 19 × 10⁻⁶ mol L⁻¹ / 0.05 m = 19 × 10⁻³ mol m⁻³ / 0.05 m = 0.38 mol m⁻⁴. Then J = 0.8 × 5 × 10⁻¹⁰ × 0.38 ≈ **1.5 × 10⁻¹⁰ mol m⁻² s⁻¹** ≈ 0.4 mg P m⁻² d⁻¹ upward (toward the water). Over a 100 km² coastal region this is ~4 t P d⁻¹ — a flux comparable to riverine P input and sufficient to sustain phytoplankton blooms when stratification blocks atmospheric reaeration. The calculation has three error sources worth flagging: (i) D_s varies with grain size, organic content, and compaction; (ii) the diffusive boundary layer thickness (~0.5–1 mm) often controls the flux more than sediment D_s; (iii) bioirrigation (worm tubes) can enhance exchange 10–100× over molecular diffusion alone — so measured fluxes often exceed Fickian predictions, and the "diffusive flux" is a lower bound.

### 20.12 Worked example — ³H–³He groundwater and ocean ventilation age

The tritium–helium-3 clock exploits the decay ³H → ³He (t½ = 12.32 yr, λ = 0.0563 yr⁻¹): ³H decays in situ while ³He remains dissolved, so the ratio of *tritiogenic* ³He to remaining ³H gives the time since isolation from the atmosphere. For a water parcel with measured ³He_trit/³H = 0.5: τ = (1/λ)·ln(1 + ³He_trit/³H) = (1/0.0563)·ln(1.5) ≈ 0.405/0.0563 ≈ **7.2 yr**. This is the basis of ocean ventilation dating: North Atlantic Deep Water shows ³H–³He ages of ~50–200 yr, while old deep Pacific waters exceed ~1,000 yr (where tritium is essentially gone and the method fails, requiring ¹⁴C or CFC/SF₆ instead). The same clock dates young groundwater: recharge in the 1960s–70s carries a bomb-³H pulse, and ³H–³He ages of <60 yr are routine in shallow aquifers. Caveats flagged: the method assumes no ³He loss (degassing, gas-phase transport), no terrigenic ³He contamination (crustal helium fluxes can add non-tritiogenic ³He), and piston-flow-like transport — in fractured or karst aquifers, dispersion and preferential flow make apparent ages non-unique.

### 20.13 Case study — Chesapeake Bay eutrophication and hypoxia

The Chesapeake Bay is the canonical North American eutrophication case study: a shallow, stratified estuary (mean depth ~8 m) receiving large nitrogen and phosphorus loads from a ~64,000 mi² watershed. The mechanism chain is quantitative: nutrient loads (historically ~ tens of thousands of tonnes N and P per year, flagged) fuel summer phytoplankton blooms; senescent organic matter sinks and is remineralized by bacteria in the bottom water, consuming O₂; stratification (fresh surface water over salty bottom water) prevents reaeration; the result is seasonal hypoxia/anoxia over large fractions of the mainstem bottom waters each summer. The chemical detail that makes it a *chemistry* case study is the redox cascade in sediments: as O₂ falls, the sequence NO₃⁻ → MnO₂ → Fe(OH)₃ → SO₄²⁻ → CO₂ as terminal electron acceptors produces characteristic porewater profiles — nitrate disappears first, then Mn²⁺ and Fe²⁺ appear, then sulfide (H₂S/HS⁻) accumulates once sulfate reduction dominates. Phosphate that was adsorbed to Fe(III) oxyhydroxides under oxic conditions is *released* when Fe³⁺ is reduced to soluble Fe²⁺ — a positive feedback where hypoxia releases the very nutrient that sustains blooms. Management (the Chesapeake Bay Program nutrient-trading and TMDL framework) targets the N and P loads directly, and dissolved-oxygen recovery since the 1980s tracks the nutrient reductions — a rare example where a biogeochemical mechanism diagnosis translated into measurable ecosystem recovery.

### 20.14 Case study — Baltic Sea dead zones and permanent anoxia

The Baltic Sea has the world's largest anthropogenically influenced marine dead zone: bottom waters below ~150–200 m in the Baltic Proper have been permanently anoxic for decades, covering ~60,000 km² (commonly cited figure, flagged). The mechanism differs from Chesapeake in being *permanent* rather than seasonal: the Baltic is strongly stratified by salinity (fresh surface inflow from rivers, saline deep water from the North Sea via the Danish straits), so deep water renews only episodically during major inflow events (every ~5–10 yr, flagged). Between inflows, organic matter exported from the productive surface accumulates and is remineralized, consuming the small O₂ inventory; once O₂ is exhausted, sulfate reduction produces H₂S, which then diffuses upward until it meets the O₂-containing layer — the sharp redoxcline where H₂S and O₂ coexist is a narrow zone of intense microbial activity. The chemical consequences are measurable: bottom-water H₂S concentrations reach hundreds of µM, phosphate and ammonium accumulate (desorption + regeneration), and the anoxic sediments become a net *source* of dissolved inorganic nutrients and a sink for N via anammox and denitrification. Cod recruitment crashes in the 1980s–90s correlated with expanding anoxia — the dead zone affects fisheries through habitat compression (fish confined to oxygenated surface layers) even without direct toxicity. The Baltic demonstrates that eutrophication-driven anoxia is not only a coastal phenomenon: in semi-enclosed seas with restricted deep-water renewal, the same redox chemistry operates on decadal timescales and regional scales.

### 20.15 Worked example — potential density and stratification stability

Whether a water column mixes or stratifies is decided by potential density σ_θ (density referenced to surface pressure). For a two-layer example: surface parcel T = 10 °C, S = 35 → σ_θ ≈ 26.9 kg m⁻³ (approximate, flagged); deeper parcel T = 4 °C, S = 35.2 → σ_θ ≈ 27.6 → the deep parcel is denser → stable stratification, no convection. The interesting cases are near-neutral: if the surface parcel warms to 12 °C while salinity drops to 34.8 (freshwater lens), σ_θ ≈ 25.9 → even more stable; conversely surface cooling to 8 °C raises σ_θ to ~27.3 — still less than 27.6, so convection requires the surface to reach ~σ_θ ≈ 27.6, i.e., T ≈ 7 °C or saltier water. This is why deep-water formation occurs only in a few high-latitude regions (North Atlantic, Southern Ocean) where winter cooling is strong enough to make surface water denser than deep water. The calculation ignores pressure effects (hence *potential* density referenced to a common pressure) and double-diffusive effects (temperature and salt diffuse at different rates, producing staircases in the thermocline — salt fingering when warm/salty overlies cool/fresh, diffusive convection when the reverse), which are first-order features of ocean interior structure but second-order for the bulk stratification budget.

### 20.16 Case study — coral reefs and ocean acidification saturation state

Ocean acidification is quantified by the aragonite saturation state Ω_arag = [Ca²⁺][CO₃²⁻]/K_sp: seawater with Ω > 1 is supersaturated and supports CaCO₃ precipitation; Ω < 1 is corrosive. Preindustrial surface-ocean Ω_arag was ~4.0–4.2 in tropical waters; it has declined ~0.1–0.15 (~3–4%) since preindustrial (flagged, exact value depends on buffer-region definition). The chemical mechanism: added CO₂ lowers pH and converts CO₃²⁻ to HCO₃⁻ (the dominant alkalinity species), reducing [CO₃²⁻] roughly proportionally; because K_sp is nearly constant, Ω tracks [CO₃²⁻]. For corals, calcification rate depends on both Ω and the energetic cost of pumping ions against the gradient — experimental studies show ~10–30% calcification decline under end-of-century high-CO₂ scenarios (flagged, species- and site-dependent). The reef-scale consequence is a shift from net accretion to net dissolution where Ω < ~3 combined with warming stress: the "carbonate budget" of a reef is the balance of gross calcification (~kg CaCO₃ m⁻² yr⁻¹, flagship values ~1–5 for healthy reefs, flagged) minus bioerosion and physical erosion. Ocean acidification thus acts as a *second* stressor alongside warming (which causes bleaching) — the two together determine whether reefs keep up with sea-level rise. The chemistry is unusual in environmental science: the perturbation is a bulk thermodynamic variable (Ω) rather than a toxicant, and the "dose" is measured in saturation-state units, not concentration.

### 20.17 Integrated quantitative problems (answers in brief)

1. **Mixing:** If river endmember Si(OH)₄ = 120 µM and ocean = 3 µM, predict conservative Si at S = 8 for S_ocean = 34. *Answer:* Si = 120 − (117/34)×8 ≈ 120 − 27.5 ≈ 92.5 µM — compare to field data to detect non-conservative inputs.
2. **Speciation:** With K'[L'] = 10² instead of 10³, what is the free-ion fraction? *Answer:* α = 101 → ~1% free — two orders of magnitude more bioavailable, showing how sensitive toxicity is to ligand concentration.
3. **Flux:** How does J change if D_s doubles or gradient doubles? *Answer:* J doubles in either case — flux is linear in both, so errors in either propagate directly.
4. **³H–³He:** What ³He/³H ratio corresponds to 30 yr? *Answer:* ratio = e^(λt) − 1 = e^(0.0563×30) − 1 = e^1.69 − 1 ≈ 4.4 — high ratios are needed for old ages because the clock runs on the *ratio*, not absolute activities.
5. **Redox cascade:** In a sediment core, you observe NO₃⁻ depleted at 1 cm, Mn²⁺ peak at 3 cm, Fe²⁺ peak at 6 cm, and H₂S at 10 cm. Rank the terminal electron acceptors by decreasing energy yield and explain the depth order. *Answer:* O₂ > NO₃⁻ > MnO₂ > Fe(OH)₃ > SO₄²⁻ > CO₂/CH₄ — microbes use the highest-energy acceptor first, so the depth profile is a vertical redox ladder; the Mn/Fe peaks mark the zones where those oxides are being reduced, and H₂S marks sulfate reduction after all higher acceptors are exhausted.
6. **Ω decline:** If surface [CO₃²⁻] falls from 250 to 210 µmol kg⁻¹ at constant [Ca²⁺] = 10.28 mmol kg⁻¹ and K_sp(arag) = 6.7 × 10⁻⁷, what is the Ω change? *Answer:* Ω_ara = (0.01028 × 250e-6)/6.7e-7 ≈ 3.83 → (0.01028 × 210e-6)/6.7e-7 ≈ 3.22 — a ~16% decline, consistent with observed ocean-acidification trends and enough to shift marginal reefs toward net dissolution where bioerosion is high.

## 21. Synthesis, glossary, and bibliography

Aquatic and marine chemistry is the study of a complex, coupled physical–chemical–biological system where speciation, redox, gas exchange, and particle interactions determine chemical fate. Key competencies: carbonate system calculations, metal speciation, nutrient cycling, redox ladder, gas–water exchange, and sediment–water interactions. The field faces pressing challenges from eutrophication, ocean acidification, deoxygenation, and emerging contaminants.

**Glossary:**

- **Alkalinity (TA):** conservative measure of proton-accepting capacity; dominated by HCO₃⁻/CO₃²⁻.
- **Anammox:** anaerobic ammonium oxidation; NH₄⁺ + NO₂⁻ → N₂.
- **AOM:** anaerobic oxidation of methane (coupled to sulfate reduction).
- **Aragonite/calcite saturation:** Ω = [Ca²⁺][CO₃²⁻]/Ksp; >1 stable, <1 dissolves.
- **BCR extraction:** sequential extraction scheme for metal fractions in sediments.
- **DIC:** dissolved inorganic carbon (CO₂ + HCO₃⁻ + CO₃²⁻).
- **Euphotic zone:** depth where PAR >1% surface (~where photosynthesis can occur).
- **OMZ:** oxygen minimum zone (OMZs typically 200–1000 m in tropical oceans).
- **Piston velocity ($k_L$):** gas transfer velocity (m s⁻¹).
- **Redfield ratio:** C:N:P ≈ 106:16:1 for marine plankton.
- **SEM-AVS:** simultaneously extracted metals vs. acid volatile sulfide — predicts metal bioavailability in anoxic sediments.
- **Speciation:** distribution of an element among chemical forms.
- **pCO₂:** partial pressure of CO₂ in equilibrium with water.

**Selected bibliography:**

- Stumm & Morgan, *Aquatic Chemistry*, 3rd ed., Wiley.
- Morel & Hering, *Principles and Applications of Aquatic Chemistry*, Wiley.
- Pilson, *An Introduction to the Chemistry of the Sea*, 2nd ed., Cambridge.
- DOE (1994) *Handbook of Methods for the Analysis of the Various Parameters of the Carbon Dioxide System in Sea Water* (Dickson & Goyet, eds.).
- Dickson, Sabine & Christian (eds.), *Guide to Best Practices for Ocean CO₂ Measurements* (PICES Special Publication 3).
- Zeebe & Wolf-Gladrow, *CO₂ in Seawater: Equilibrium, Kinetics, Isotopes*, Elsevier.
- Santschi & Hung (eds.), *Environmental Colloids and Particles*, Academic Press.
- Grasshoff, Kremling & Ehrhardt, *Methods of Seawater Analysis*, 3rd ed., Wiley-VCH.
- Strickland & Parsons, *A Practical Handbook of Seawater Analysis*, 2nd ed., UNESCO.
