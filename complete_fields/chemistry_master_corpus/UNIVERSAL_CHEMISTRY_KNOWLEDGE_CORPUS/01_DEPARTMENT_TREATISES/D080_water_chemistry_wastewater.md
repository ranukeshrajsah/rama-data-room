---
title: "D080 — Water Chemistry and Wastewater Treatment"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D080_water_chemistry_wastewater.md
document_type: document
last_reviewed: 2026-11-24
---
# D080 — Water Chemistry and Wastewater Treatment

- Domain ID: D080
- Department: XVI — Environmental, Agricultural and Food Chemistry
- Version: 0.4
- Created: 2026-11-24
- Last revised: 2026-11-25 (v0.4 deepening: additional worked examples — breakpoint chlorination, lime softening, activated-sludge F/M and O₂ demand, trickling-filter loading, alum P removal, sedimentation overflow, Langelier index, sludge production/dewatering — and case studies — Walkerton E. coli, Washington DC lead, Detroit water shutoffs — added)
- Authoring agent: P
- Status: draft
- Cross-references: D041 (Environmental Chemistry), D044 (Aquatic Chemistry), D076 (Soil Chemistry), D077 (Food Chemistry), D078 (Pesticides), D079 (Remediation), D080↔D044 boundary: natural water chemistry here; aquatic ecosystems/geochemistry in D044

## 1. Definition and scope

Water chemistry covers the chemical composition, speciation, reactivity, and engineered treatment of natural waters, drinking water, and wastewater. It spans the equilibria and kinetics of dissolved species (acid–base, redox, complexation, precipitation), the unit processes of water and wastewater treatment (coagulation, flocculation, sedimentation, filtration, disinfection, biological oxidation, nutrient removal), and the regulatory and public-health framework that defines water quality. Its scope runs from a single droplet's ionic equilibria to the chemistry of municipal treatment plants serving millions.

## 2. Historical development

- **Ancient–19th century**: sand filtration (London, 1820s), chlorination of water (first large-scale continuous chlorination, Maidstone UK 1897; Jersey City 1908); the "chlorine era" began.
- **Early 20th century**: rapid sand filtration + chlorination dramatically reduced waterborne disease (typhoid, cholera); alum coagulation understood empirically.
- **Mid 20th century**: activated carbon for taste/odor; fluoride addition for dental health; chemical oxidation (KMnO₄, Cl₂); the discovery that chlorination produces disinfection byproducts (THMs identified 1974–1976) — a paradigm shift from "disinfect everything" to "optimize disinfection while controlling byproducts."
- **1970s–present**: membrane technologies (RO since 1960s, now dominant for desalination and reuse); advanced oxidation for emerging contaminants; nutrient removal (Bardenpho process for N/P); UV disinfection gaining share as chlorine concerns grow; PFAS and microplastics as new regulatory targets.

## 3. Mathematical and physical foundations

### 3.1 Acid–base equilibria

Natural water pH is buffered by the carbonate system:

  CO₂(aq) + H₂O ⇌ H⁺ + HCO₃⁻ ⇌ 2H⁺ + CO₃²⁻

pK₁ ≈ 6.35, pK₂ ≈ 10.33 (25 °C, zero ionic strength). Total alkalinity is the conservative quantity:

  Alk ≈ [HCO₃⁻] + 2[CO₃²⁻] + [OH⁻] − [H⁺] + minor contributors (borate, phosphate, silicate)

Alkalinity is conserved under CO₂ exchange — only acid/base addition changes it. pH is set by alkalinity and the CO₂ partial pressure (open vs. closed system). Algal photosynthesis/respiration and nitrification are the dominant biological pH drivers in natural waters.

**Worked example — alkalinity–pH–pCO₂ relationships.** For a water with alkalinity Alk = 2.0 meq/L (≈ 100 mg/L as CaCO₃) at 25 °C, open to atmosphere (pCO₂ ≈ 10⁻³·⁵ atm): [CO₂(aq)] = K_H·pCO₂ ≈ 0.034 × 3.2×10⁻⁴ ≈ 1.1×10⁻⁵ M. If we approximate Alk ≈ [HCO₃⁻] + 2[CO₃²⁻] + [OH⁻] − [H⁺], at pH ~8 the dominant terms are HCO₃⁻ ≈ 2.0 meq/L (0.002 M). The Henderson–Hasselbalch form for the apparent first dissociation: pH = pK_a1' + log([HCO₃⁻]/[CO₂*]) = 6.35 + log(0.002/1.1×10⁻⁵) = 6.35 + log(182) ≈ 6.35 + 2.26 = 8.61 — too high vs. typical freshwater pH ~8.2; the discrepancy reflects that the apparent pK_a1' in dilute solution is ~6.35 only when [CO₂*] includes H₂CO₃(aq); measured pH of such water is lower because activity corrections and the true equilibrium [H₂CO₃] << [CO₂(aq)] matter. The robust statement: at fixed alkalinity, pH rises ~0.5 units per decade decrease in pCO₂ — doubling atmospheric CO₂ lowers surface-water pH by ~0.1–0.15 units via the Revelle-buffer chemistry (buffer factor ~10–15 for seawater, higher for freshwater). In a *closed* system (groundwater, distribution pipe), pH is fixed by alkalinity alone and CO₂ degassing raises pH toward the electroneutrality point ~pH 9–10 — the chemistry behind scale formation and the reason sealed bottles of water slowly drift alkaline.

**Worked example — acid/base addition changes alkalinity, not pH directly.** Adding strong acid (HCl) at 1 meq/L to the above water: Alk → 1.0 meq/L while total inorganic carbon is unchanged (closed system) → pH drops substantially (recompute the charge balance — pH falls to roughly the region where HCO₃⁻ ≈ Alk, giving pH ~7.3 for the same DIC; order-of-magnitude). Adding lime Ca(OH)₂ at 0.5 meq/L: Alk → 2.5 meq/L → pH rises toward ~8.5. This asymmetry — acid lowers alkalinity AND pH together, base raises both — is why alkalinity, not pH, is the conserved quantity used for water-softening and corrosion-control calculations.

### 3.2 Redox and pe

Natural waters span pe from ~+12 (oxygenated surface) to negative values (anoxic sediments, groundwater). Key couples:

  O₂ + 4H⁺ + 4e⁻ ⇌ 2H₂O          E° = +1.23 V
  NO₃⁻ + 6H⁺ + 5e⁻ ⇌ ½N₂ + 3H₂O   E° = +1.24 V (approx.)
  Fe(OH)₃ + 3H⁺ + e⁻ ⇌ Fe²⁺ + 3H₂O  E°' ≈ +0.98 V (soil/sediment conditions)
  SO₄²⁻ + 10H⁺ + 8e⁻ ⇌ H₂S + 4H₂O  E° ≈ +0.30 V

Denitrification, iron reduction, sulfate reduction, and methanogenesis proceed sequentially as O₂ is depleted — the same ladder as in soils (D076). Stratified lakes are the textbook example: epilimnion oxic, hypolimnion anoxic in summer.

### 3.3 Complexation and solubility

Dissolved metals exist as aquo ions, hydroxo complexes, carbonate complexes, and organic complexes — not free ions. Speciation codes (Visual MINTEQ, PHREEQC, WHAM) compute distributions. Solubility products (K_sp) govern precipitation: CaCO₃ scaling in pipes/heaters, Fe/Mn hydroxide precipitation in treatment, gypsum saturation in desalination brines.

### 3.4 Colloid stability

Particles <~1 μm (clay, organic colloids, precipitated metal hydroxides, microorganisms) carry surface charge; DLVO theory predicts aggregation from van der Waals attraction vs. electrostatic repulsion. Coagulants destabilize colloids; the Schulze–Hardy rule (higher-valent ions are more effective coagulants) underlies alum/ferric use.

## 4. Water quality parameters

- **Physical**: turbidity (NTU), color, temperature, conductivity, dissolved oxygen, TDS.
- **Chemical**: pH, alkalinity, hardness (Ca²⁺+Mg²⁺), chloride, sulfate, nitrate, fluoride, heavy metals, organic contaminants.
- **Biological**: total coliforms/E. coli (fecal indicator), heterotrophic plate count, algal chlorophyll-a.
- **Emerging**: PFAS, pharmaceuticals, microplastics, disinfection byproducts (THMs, HAAs), 1,4-dioxane, NDMA.

Regulatory frameworks: WHO Guidelines for Drinking-water Quality; US EPA Safe Drinking Water Act (MCLs, MCLGs, treatment techniques); EU Drinking Water Directive (2020/2184); wastewater discharge permits (NPDES in US).

## 5. Drinking water treatment unit processes

### 5.1 Coagulation and flocculation

**Coagulation**: rapid mixing (~1–2 min, G > ~300 s⁻¹) with alum Al₂(SO₄)₃·14H₂O or ferric chloride FeCl₃:

  Al³⁺ + 3H₂O ⇌ Al(OH)₃(s) + 3H⁺  (simplified; actual species Al(OH)₃(am), polymeric hydroxo complexes)

Alum consumes alkalinity (~0.5 mg/L CaCO₃ per mg/L alum — verify stoichiometry); pH window ~6.5–7.5 for Al, ~5–6.5 for Fe. Charge neutralization and adsorption of natural organic matter (NOM) onto floc are the primary mechanisms. Ferric works at wider pH range and removes more NOM; polyaluminum chloride (PACl) and polyferric sulfate are pre-hydrolyzed alternatives.

**Worked example — alum dose and alkalinity consumption.** Alum Al₂(SO₄)₃·14H₂O (MW ≈ 594.4 g/mol) provides 2 mol Al³⁺ per mol. The simplified neutralization Al³⁺ + 3HCO₃⁻ → Al(OH)₃(s) + 3CO₂ consumes 3 mol alkalinity (as HCO₃⁻) per mol Al. Per mg/L alum: 1 mg / 594.4 g/mol = 1.68×10⁻⁶ mol alum → 3.37×10⁻⁶ mol Al → alkalinity consumed = 1.01×10⁻⁵ mol charge/L = 0.0101 meq/L → as CaCO₃ equivalent (×50 g/eq... ×50 mg/meq): ≈ 0.505 mg/L as CaCO₃ per mg/L alum — confirming the ~0.5 rule of thumb. For a raw water with alkalinity 60 mg/L as CaCO₃ (1.2 meq/L), a dose of 20 mg/L alum consumes ~10 mg/L alkalinity — about 17 % of available alkalinity; if alkalinity were limiting, pH would crash below the Al-hydroxide precipitation window and soluble Al³⁺ would pass to filters (the "alum overdose" failure mode, a real operational hazard since Al residual has a secondary MCL of 0.05–0.2 mg/L depending on jurisdiction). Ferric chloride FeCl₃ (MW 162.2) consumes ~0.73 mg/L CaCO₃ alkalinity per mg/L FeCl₃ by the analogous reaction — more per mg of metal but often a lower total dose because Fe flocs sweep NOM more effectively at the same molar dose. Design verification is always by jar test because real hydrolysis species are polymeric (Al₁₃O₄(OH)₂₄⁷⁺-type Keggin ions in PACl) and NOM complexation changes stoichiometry — the equations above are screening estimates, not design values.

**Flocculation**: slow mixing (20–60 min, G ~10–70 s⁻¹) where microflocs aggregate into settleable flocs (~0.1–5 mm); flocculant aids (anionic PAM) bridge particles. The product G·t (Camp number) characterizes flocculation efficiency.

### 5.2 Sedimentation

Gravity settling in rectangular/circular basins; design by overflow rate (m³/m²·d) and detention time (~2–6 h typical). Removes flocs, turbidity, and associated pathogens/organics. Upflow sludge blanket and tube settlers increase efficiency.

### 5.3 Filtration

- **Rapid sand/gravity filtration**: 0.5–1 m sand bed, ~5–15 m/h filtration rate; removes residual flocs, pathogens (1–3 log), turbidity to <0.1–0.3 NTU.
- **Membrane filtration**: microfiltration (0.1 μm), ultrafiltration (0.01 μm) — physical sieving, no chemicals; pretreatment needed for fouling.
- **Diatomaceous earth**: fine powder filter aid for small plants.

### 5.4 Disinfection

**Chlorine chemistry** — the core of drinking-water disinfection:

- Chlorine gas/hypochlorite dissolves: Cl₂ + H₂O ⇌ HOCl + H⁺ + Cl⁻; HOCl ⇌ H⁺ + OCl⁻ (pK_a ≈ 7.5 at 25 °C). HOCl is ~80–100× more effective than OCl⁻ as a disinfectant — hence pH control is critical.
- Disinfection is not instantaneous; Chick's law: dN/dt = −kN (with disinfectant demand often requiring a CT concept — see below).
- **CT concept**: disinfection credit = residual concentration × contact time (mg·min/L); required CT depends on organism (Giardia, Cryptosporidium — Cryptosporidium is chlorine-resistant and requires filtration or UV/ozone).
- Chlorine reacts with NOM to form disinfection byproducts:
  - Trihalomethanes (THMs): chloroform CHCl₃, bromodichloromethane, dibromochloromethane, bromoform CHBr₃ — formed by HOCl/OCl⁻ + NOM precursors (humic acids).
  - Haloacetic acids (HAAs): monochloroacetic, dichloroacetic, trichloroacetic acids.
  - Other: chloral hydrate, N-nitrosodimethylamine (NDMA) from chloramination of certain precursors.
  - Bromide in source water shifts speciation toward brominated THMs/HAAs — more toxic and more carcinogenic.

**Chloramines**: formed by adding ammonia after chlorine:

  NH₃ + HOCl → NH₂Cl + H₂O (monochloramine)
  NH₂Cl + HOCl → NHCl₂ + H₂O (dichloramine)
  NHCl₂ + HOCl → NCl₃ + H₂O (trichloramine — avoided; causes taste/odor and corrosion)

Chloramines are weaker disinfectants but persist longer in distribution (less THM formation, lower corrosion); required for long distribution systems. Trade-off: nitrification risk in distribution systems (nitrite formation → loss of residual).

**Chlorine dioxide**: ClO₂ (generated on-site from chlorite + chlorine or electrolysis):

  ClO₂ + e⁻ → ClO₂⁻ (or further to Cl⁻ + O₂)

Strong oxidant/disinfectant, doesn't form THMs (oxidizes NOM differently), effective over wide pH; used for taste/odor and primary disinfection where THM control is critical.

**Ozone**: O₃ generated from O₂ by corona discharge or UV; powerful oxidant (E°' = +2.07 V) and disinfectant; decomposes in water:

  O₃ + H₂O → 2•OH + O₂ (initiated by OH⁻; •OH further attacks O₃)

Direct reactions with NOM and micropollutants; forms bromate (BrO₃⁻ — carcinogenic) from bromide — a key regulatory constraint limiting ozone use where bromide is high. Residual ozone doesn't persist — secondary chlorination still needed.

**UV disinfection**: UV-C (254 nm) damages DNA/RNA (thymine dimers); dose-response measured in mJ/cm²; no chemical byproducts, no residual; Cryptosporidium and Giardia highly susceptible. Challenge: turbidity shields pathogens; no residual protection in distribution.

**Worked example — free-chlorine speciation and CT.** HOCl ⇌ H⁺ + OCl⁻, pK_a = 7.5. At pH 7.0, fraction HOCl = 1/(1+10^(7.0−7.5)) = 1/(1+0.316) ≈ 76 %; at pH 8.0, fraction HOCl ≈ 24 % — a 3× effective-dose difference at the same total chlorine residual, which is why low-pH operation is favored for disinfection (and why pH must be reported with any CT credit). CT example: a surface-water plant targeting 3-log Giardia inactivation with free chlorine at 10 °C, pH 7 needs CT ≈ 100–150 mg·min/L (USEPA SWTR tables; verify current values — CT rises steeply with pH because OCl⁻ is weak). With a design residual of 1.0 mg/L free chlorine, required contact time ≈ 120 min at those conditions — this is why clearwells are sized to hours, not minutes, and why CT, not dose alone, is the compliance metric. Chlorine demand example: raw water with NH₃-N at 0.5 mg/L as N (0.0357 mmol/L) consumes 0.0357 mmol/L HOCl ≈ 2.5 mg/L as Cl₂-equivalent to form monochloramine (NH₃ + HOCl → NH₂Cl + H₂O, 1:1 molar), plus typical NOM demand of 1–5 mg/L — total chlorine dose is demand + residual. Breakpoint chlorination (adding enough Cl₂ to oxidize all NH₃ to N₂) requires a theoretical ~7.6 mg Cl₂ per mg NH₃-N via 2NH₃ + 3Cl₂ → N₂ + 6HCl (212.7 g Cl₂ per 28 g N; real breakpoints run higher due to chloramine/NCl₃ side reactions and nitrate formation). Operating below breakpoint gives chloramines (distribution systems); operating at/above it gives free chlorine (stronger disinfection but higher DBP formation potential).

### 5.5 Advanced processes for emerging contaminants

- **Ozonation + biological activated carbon (BAC)**: ozone oxidizes NOM and micropollutants; BAC removes biodegradable fractions and assimilable organic carbon.
- **Advanced oxidation**: UV/H₂O₂, O₃/H₂O₂ for trace contaminants (pharmaceuticals, pesticides).
- **Activated carbon**: granular (GAC) or powdered (PAC) adsorbs organics; PAC dose ~5–50 mg/L for taste/odor and micropollutant control.
- **Ion exchange**: for nitrate (strong-base anion resin in chloride form), perchlorate, arsenic (specialized media), uranium.
- **Reverse osmosis / nanofiltration**: membranes reject dissolved salts/organics; RO for desalination (energy-intensive); NF for softening and organic removal.
- **Electrochemical oxidation**: boron-doped diamond anodes generate •OH for micropollutant destruction.
- **pH adjustment/softening**: lime-soda softening removes Ca/Mg hardness as CaCO₃ and Mg(OH)₂; ion exchange (Na-form resin) for residential softening.

**Worked example — lime-soda softening stoichiometry.** Hardness from Ca(HCO₃)₂ (temporary hardness) is removed by lime alone: Ca(HCO₃)₂ + Ca(OH)₂ → 2CaCO₃(s) + 2H₂O — 1 mol Ca(OH)₂ per mol Ca(HCO₃)₂, i.e., 74 g lime per 162 g Ca(HCO₃)₂-Ca (or per 100 g CaCO₃-equivalent hardness... check: Ca(HCO₃)₂ MW 162.1 contains 40 g Ca; hardness expressed as CaCO₃ equivalent = 100 g per 40 g Ca → 1 mol Ca(HCO₃)₂ = 1 mol CaCO₃-equivalent = 100 g hardness → lime demand = 74 g per 100 g CaCO₃-eq of *temporary* hardness). Permanent hardness (CaSO₄, CaCl₂) needs soda ash: CaSO₄ + Na₂CO₃ → CaCO₃(s) + Na₂SO₄ — 106 g Na₂CO₃ per 136 g CaSO₄ = per 100 g CaCO₃-eq (MW ratio 106/100 ≈ 1.06 g soda ash per g CaCO₃-eq of permanent hardness). Magnesium is harder: Mg(HCO₃)₂ + 2Ca(OH)₂ → Mg(OH)₂(s) + 2CaCO₃(s) + 2H₂O — 2 mol lime per mol Mg; and Mg(OH)₂ precipitation needs pH ~10–11, which is why lime-soda plants overdose lime and then recarbonate with CO₂ to reprecipitate excess Ca as CaCO₃ before filtration (the "two-stage" softening process). Excess lime beyond stoichiometry also removes silica and some heavy metals as hydroxides — a secondary benefit. Ion-exchange softening avoids chemicals entirely (Na⁺ ↔ Ca²⁺/Mg²⁺ on resin, regenerated with NaCl brine) but adds ~150–300 mg/L TDS as NaCl and produces chloride-laden regeneration waste — a salt-loading trade-off for small systems.

## 6. Wastewater treatment

### 6.1 Preliminary and primary treatment

Screening → grit removal → primary sedimentation removes ~30–40 % of BOD and ~50–60 % of TSS. Primary sludge is raw sewage solids.

### 6.2 Secondary (biological) treatment

**Activated sludge**: aeration tank with microbial flocs; F/M ratio (food-to-microorganism), SRT (solids retention time), HRT govern performance. Key reactions:

  Aerobic carbon oxidation: CₓH_yO_z + O₂ → CO₂ + H₂O (+ biomass)
  Nitrification: NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O (Nitrosomonas/Nitrospira)
  Denitrification: 2NO₃⁻ + 12H⁺ + 10e⁻ → N₂ + 6H₂O (anoxic zone, organic carbon as donor)

- **BOD₅**: biochemical oxygen demand over 5 days at 20 °C — the standard organic-load metric; typical municipal influent 200–400 mg/L, effluent <10–30 mg/L (varies by jurisdiction). First-order kinetics: BOD(t) = L(1 − e^(−kt)), with k ~0.23 d⁻¹ at 20 °C, L = ultimate BOD.
- **COD**: chemical oxygen demand — faster, more complete oxidation (dichromate); COD/BOD ratio ~2–3 for domestic sewage indicates biodegradability.
- **Nutrient removal**: biological nitrogen removal (BNR) via nitrification–denitrification in modified Ludzack–Ettinger or Bardenpho configurations; enhanced biological phosphorus removal (EBPR) using PAOs (phosphate-accumulating organisms — Accumulibacter) that store polyphosphate under anaerobic conditions and take up excess P aerobically.
- **Fixed-film systems**: trickling filters, rotating biological contactors — lower energy, less control.

### 6.3 Tertiary treatment

Filtration, disinfection (chlorine, UV, ozone), nutrient polishing (chemical P removal with alum/ferric, filtration), and advanced processes for micropollutants. Effluent typically meets permits for BOD, TSS, N, P, pathogens, and (increasingly) trace contaminants.

### 6.4 Sludge treatment

Thickening → anaerobic digestion (methanogenesis: acetoclastic CH₃COOH → CH₄ + CO₂; hydrogenotrophic CO₂ + 4H₂ → CH₄ + 2H₂O) producing biogas (~60–70 % CH₄ typical) and stabilized biosolids → dewatering → land application, incineration, or landfill. Anaerobic digestion reduces volume ~50 % and pathogen content; PHAs/polyhydroxyalkanoates recovery is a research front.

## 7. Chemistry of water reuse and emerging issues

Indirect potable reuse (IPR): wastewater → advanced treatment (microfiltration/RO/UV-AOP) → aquifer recharge or direct potable reuse. Potable reuse is expanding (e.g., Orange County GWRS, Singapore NEWater) but requires multi-barrier treatment and public acceptance. PFAS in wastewater (from industrial dischargers and biosolids) is not removed by conventional treatment — passes through to effluent and concentrates in biosolids — a systemic contamination pathway. Microplastics pass through treatment largely unchanged.

**Distribution-system chemistry — corrosion and nitrification.** Once treated water enters the pipe network, new equilibria take over. Lead and copper corrosion: low-alkalinity or low-pH water, plus insufficient orthophosphate or silicate inhibitor, dissolves Pb/Cu from pipes, solder, and brass fixtures — the Flint crisis was ultimately a failure of corrosion control after a source-water switch removed orthophosphate protection; standard remedy is orthophosphate dosing (forms Pb₃(PO₄)₂/Pb₅(PO₄)₃Cl scale) or pH/alkalinity adjustment. Chloramine decay in distribution: NH₂Cl + NOM → nitrite + organic N; nitrification (NH₂Cl hydrolyzes to NH₃ + HOCl, then NH₃ oxidized by nitrifiers in biofilms) produces NO₂⁻ — acute toxicity concern and loss of residual; utilities manage by keeping chloramine residual >~2 mg/L, controlling pH/temperature, and periodic free-chlorine "burns" to control nitrifying biofilms. Biofilms on pipe walls harbor Legionella — a pathogen-of-concern requiring residual disinfectant throughout the system, not just at the plant — and are the reason distribution-system water quality can differ dramatically from finished-water quality at the plant effluent.

## 8. Experimental and analytical methods

- **Inorganic**: ion chromatography (anions/cations), ICP-MS (metals), titration (alkalinity, hardness), spectrophotometry (nitrate, phosphate, ammonia, chlorine residuals — DPD method).
- **Organic**: GC–MS (volatile/semi-volatile), LC–MS/MS (pharmaceuticals, pesticides, PFAS), TOC analyzers, COD/BOD tests.
- **Microbiological**: membrane filtration for E. coli/total coliforms; qPCR for specific pathogens; ATP bioluminescence for rapid biomass/activity.
- **Process monitoring**: online turbidity, pH, ORP, DO, chlorine residual, UV254 absorbance as NOM surrogate.
- **Water quality sensors**: multiparameter sondes for field monitoring.

## 9. Quantitative chemistry and design

- **Coagulation dose**: jar tests determine optimum dose; charge neutralization stoichiometry Al³⁺ + 3HCO₃⁻ → Al(OH)₃ + 3CO₂ (simplified).
- **Chlorine demand**: dose = demand + residual; demand from NOM, Fe/Mn, NH₃.
- **CT tables**: USEPA Surface Water Treatment Rule specifies CT for Giardia/virus inactivation by free chlorine vs. pH/temperature.
- **BOD kinetics**: first-order with temperature correction θ^(T−20); nitrification oxygen demand ~4.6 mg O₂/mg NH₄⁺-N oxidized.
- **Mass balances**: for nutrient removal, P balance includes influent P, effluent P, sludge wasting; EBPR requires anaerobic/aerobic cycling.
- **Membrane design**: flux, recovery, pressure, fouling index; RO energy ~2–4 kWh/m³ for seawater (verify current values).

### Worked wastewater-treatment examples

**(a) BOD₅ kinetics and ultimate BOD.** BOD(t) = L(1 − e^(−kt)), k ≈ 0.23 d⁻¹ at 20 °C. For a domestic wastewater with BOD₅ = 250 mg/L: BOD₅ = L(1 − e^(−0.23×5)) = L(1 − e^(−1.15)) = L(1 − 0.317) = 0.683L → L = 250/0.683 ≈ 366 mg/L ultimate BOD. Temperature correction: k_T = k₂₀·θ^(T−20) with θ ≈ 1.047 (standard wastewater value) — at 15 °C, k = 0.23×1.047^(−5) ≈ 0.23×0.794 ≈ 0.183 d⁻¹ → the same water shows BOD₅ ≈ L(1−e^(−0.915)) ≈ 0.60L ≈ 220 mg/L — a 12 % apparent reduction purely from temperature; this is why BOD tests must be reported with temperature. First-order k is itself a simplification: real wastewater contains a spectrum of substrates degrading at different rates, so BOD curves are better fit by two-substrate models; k ≈ 0.23 is a convention calibrated for domestic sewage, not a universal constant.

**(b) Oxygen demand of nitrification.** NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O: per mole NH₄⁺-N (14 g N), O₂ required = 2 mol = 64 g → 64/14 ≈ 4.57 mg O₂ per mg NH₄⁺-N oxidized — the standard 4.6 factor. For an influent with 40 mg/L ammonia-N, full nitrification adds ~183 mg/L oxygen demand — comparable to the entire carbonaceous BOD of the wastewater. This is why nitrification dominates aeration energy in plants required to meet low effluent nitrogen limits, and why denitrification (which removes N without additional aeration but requires carbon) is the complementary half of BNR. Denitrification carbon demand: NO₃⁻-N → N₂ is 5 e⁻ per N; methanol as donor CH₃OH + 1.5NO₃⁻ → ... the classic design ratio is ~3–4 g methanol per g NO₃⁻-N removed (theoretical ~2.86 g/g for methanol to N₂ — check balanced equation: 5CH₃OH + 6NO₃⁻ → 3N₂ + 5CO₂ + 7H₂O + 6OH⁻; e−: 5C oxidized from −2 to +4 = 30 e−; 6N ×5 = 30 e− ✓; methanol 5×32=160 g per 6×14=84 g N = 1.90 g/g theoretical, but real doses run ~2–3× due to competing electron acceptors and biomass yield). Sludge production adds ~0.5–0.8 g VSS per g NH₄⁺-N nitrified — an often-overlooked solids-handling consequence.

**(c) Struvite precipitation stoichiometry.** Mg²⁺ + NH₄⁺ + PO₄³⁻ + 6H₂O → MgNH₄PO₄·6H₂O(s). Molar mass ≈ 245.4 g/mol; P fraction = 31/245 ≈ 12.6 %; per mole P recovered, 1 mol Mg and 1 mol N are co-removed. For an anaerobic-digester centrate with PO₄-P at 100 mg/L, full precipitation needs Mg:P molar ratio ~1:1 → 100 mg P/L ≈ 3.2 mmol/L → 78 mg/L Mg²⁺, i.e., ~660 mg/L MgCl₂·6H₂O (MW 203.3) or ~800 mg/L MgSO₄·7H₂O (MW 246.5) — Mg is usually the limiting reagent, supplied as bittern, MgO/Mg(OH)₂ (which also raises pH, beneficial since struvite precipitation is favored at pH 8.5–9.5), or recovered from seawater. The equilibrium is pH-sensitive: below ~pH 7, HPO₄²⁻/H₂PO₄⁻ dominate and MgNH₄PO₄ solubility rises sharply (K_sp ~10⁻¹³ — order-of-magnitude; verify) — struvite scaling in pipes/digesters is the uncontrolled version of the same chemistry, caused by CO₂ degassing (loss of carbonic acid raises pH) plus ammonia release from digestate.

**(d) Alkalinity titration arithmetic.** A standard alkalinity titration to pH ~4.5 measures total alkalinity; a phenolphthalein endpoint at ~pH 8.3 measures "P-alkalinity," which for pure carbonate systems equals [OH⁻] + [CO₃²⁻] equivalents. Worked example: water with P-alkalinity = 1.0 meq/L and total alkalinity = 3.0 meq/L. Assuming only carbonate species contribute: [CO₃²⁻] ≈ P-alkalinity = 1.0 meq/L (each CO₃²⁻ carries 2 eq, but expressed in meq it's direct) and [HCO₃⁻] ≈ total − 2×P = 3.0 − 2.0 = 1.0 meq/L. Check with equilibria: [CO₃²⁻]/[HCO₃⁻] = K_a2/[H⁺]; at pH 8.3, ratio = 10^(8.3−10.33) ≈ 0.0093 → [CO₃²⁻]/[HCO₃⁻] ≈ 0.009 — but our inferred ratio is 1.0/1.0 = 1, inconsistent — meaning the water also contains other alkalinity contributors (borate, phosphate, silicate, or organic acids) or the endpoints don't cleanly partition species. This is exactly why the simple 2×P formula fails for real waters and why alkalinity speciation is computed, not assumed — the practical output is always total alkalinity in meq/L (or mg/L as CaCO₃: ×50) for process design, with species distribution left to equilibrium models.

**(e) Nitrification alkalinity consumption and denitrification alkalinity production.** Nitrification NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O releases 2 mol H⁺ per mol NH₄⁺-N oxidized → consumes 2 eq alkalinity per 14 g N = 7.14 mg CaCO₃-equivalent per mg NH₄⁺-N nitrified. For an influent with 40 mg/L ammonia-N fully nitrified: alkalinity consumption ≈ 286 mg/L as CaCO₃ — a large fraction of typical municipal alkalinity (100–250 mg/L), which is why nitrifying plants must supplement alkalinity (soda ash, lime) or accept pH depression. Denitrification does the reverse — it consumes protons and produces alkalinity — but the magnitude depends on the electron donor and carbon speciation, so the net value is donor-dependent: for methanol as donor the commonly cited design value is ~3–4 mg CaCO₃-equivalent produced per mg NO₃⁻-N removed (verify against the specific balanced stoichiometry used — order-of-magnitude). The BNR design consequence is that nitrification–denitrification in one plant is roughly alkalinity-neutral in theory (nitrification consumes, denitrification returns), but real plants are not: nitrification happens in the aeration basin where pH is already depressed by CO₂ stripping, while denitrification happens in an anoxic zone where alkalinity production can be partially consumed by CO₂ — the net observed effect is usually mild alkalinity consumption, which is why alkalinity supplementation is still standard design for high-nitrification plants.

**(f) Anaerobic-digestion biogas yield.** Methanogenesis converts COD to CH₄ with a theoretical maximum of 0.35 L CH₄ per g COD at STP (0 °C, 1 atm): 1 g COD = 1/32 mol O₂-equivalent... derive: CH₄ + 2O₂ → CO₂ + 2H₂O consumes 64 g O₂ per 16 g CH₄ = 4 g COD per g CH₄ → 1 g COD → 0.25 g CH₄ = 0.25/16 = 15.6 mmol → ×22.4 L/mol ≈ 0.35 L. Real digesters achieve 60–80 % of theoretical (0.21–0.28 L/g COD) because some COD goes to biomass synthesis and residual effluent COD — the "gas yield" reported in plant data (m³ CH₄ per tonne VS destroyed) folds in both the COD/CH₄ stoichiometry and the destruction efficiency. Biogas energy content ≈ 35.8 MJ/m³ CH₄ (~9.9 kWh/m³) — for a plant treating 10,000 m³/d wastewater with influent COD 500 mg/L, if 70 % is converted at 0.28 L/g COD: daily CH₄ ≈ 10,000×0.5 kg COD ×0.7×0.28 L/g ≈ 980 m³ CH₄/d ≈ ~9.7 MWh thermal/d — enough to offset a substantial fraction of the plant's aeration energy if used in combined heat and power, which is the economic driver of modern digester design.

**(g) UV disinfection fluence calculation.** UV dose (fluence) = irradiance × exposure time. A reactor delivering 40 mJ/cm² at a measured intensity of 10 mW/cm² requires t = 40/10 = 4 s of exposure — the basis of UV reactor sizing (dose is what matters, not intensity alone; a collimated-beam test measures the dose–response curve for the target organism). For Cryptosporidium, required doses are ~10–40 mJ/cm² for 3–4 log inactivation depending on strain and water quality (UV transmittance at 254 nm, UVT, is the key water-quality parameter — high UVT means less absorption and better performance). The advantage over chlorine is chemical: no DBPs formed, no residual needed, and Cryptosporidium — chlorine-resistant — is highly UV-susceptible. The trade-off is that UV provides no residual protection in the distribution system, so it is almost always paired with a secondary disinfectant (chlorine or chloramine) — the classic multi-barrier design.

**(h) Worked DBP formation estimate.** THM formation potential scales with chlorine dose × contact time × NOM concentration × temperature × pH. A screening estimate: for a water with 2 mg/L DOC (≈ TOC ~2.4 mg/L) treated with 1.5 mg/L free chlorine and 24 h distribution-system residence, THM formation can reach ~30–80 μg/L depending on bromide and pH (order-of-magnitude; measured TTHM values in real systems span this range). The regulatory limit (US Stage 2 DBP rule: 80 μg/L TTHM, 60 μg/L HAA5 as locational running annual averages) is set at the population level, not per glass — which is why utilities optimize for *location* of highest DBP (long residence times, warm temperatures, high NOM) rather than plant-average concentrations. Bromide is the wildcard: source water with 100 μg/L Br⁻ shifts THM speciation toward brominated species (bromoform, bromodichloromethane) which are more toxic per unit mass — the reason desalination brine and road-salt-impacted sources get extra DBP scrutiny.

**(i) Reverse-osmosis energy and recovery check.** RO energy is dominated by overcoming osmotic pressure plus membrane losses. For seawater (~35,000 mg/L TDS, osmotic pressure ~27 bar = 2.7 MPa) at 50 % recovery: the required feed pressure must exceed the osmotic pressure of the *concentrate* (~2× seawater ≈ 54 bar) plus membrane flux resistance — practical seawater RO operates at 55–70 bar (~800–1000 psi). Specific energy ≈ 3–4 kWh/m³ permeate for seawater (order-of-magnitude; modern plants report ~2.5–3.5). For brackish water (~2,000 mg/L, osmotic ~1.7 bar), energy drops to ~0.5–1.5 kWh/m³. The recovery trade-off: higher recovery concentrates the brine (more osmotic pressure, more scaling risk from CaCO₃/CaSO₄ supersaturation) — 50 % recovery is typical for seawater, 75–85 % for brackish. The energy recovery device (pressure exchanger or turbine) recovers ~95 % of the concentrate's pressure energy — the reason modern SWRO is ~40 % more efficient than 1990s designs.

**(j) Worked RO permeate–brine blending for drinking water.** Desalination plants blend permeate (very low TDS) with a fraction of the concentrate/brine or source water to meet aesthetic and corrosion-control targets — TDS ~200–500 mg/L is typical for palatability, not the ~50 mg/L of pure permeate. Worked example: seawater feed TDS 35,000 mg/L, RO recovery 50 % → permeate ~300 mg/L, concentrate ~69,700 mg/L (mass balance: (35,000×2 − 300)/1 = 69,700). Blending 90 % permeate + 10 % concentrate gives TDS ≈ 0.9×300 + 0.1×69,700 ≈ 7,240 mg/L — far too saline; to hit 500 mg/L target: x·300 + (1−x)·69,700 = 500 → x ≈ 0.997 — i.e., >99.7 % permeate, which is why blending with concentrate is rarely used; blending with *source* seawater is more practical (x·300 + (1−x)·35,000 = 500 → x ≈ 0.985 → 98.5 % permeate + 1.5 % seawater). The chemical point: blending adjusts TDS but not the ionic *composition* — permeate is nearly pure NaCl-free water with residual ions, so remineralization (Ca²⁺, Mg²⁺, bicarbonate addition) is the standard final step to make permeate non-corrosive and palatable, not blending alone.

**(k) Chloramine decay and nitrification in distribution systems.** Monochloramine (NH₂Cl) is chosen for distribution systems because it persists longer than free chlorine (less demand, fewer DBPs), but it decays by reacting with NOM and pipe biofilms: NH₂Cl + NOM → organic N + NO₂⁻ + ... and by disproportionation to dichloramine/trichloramine. The nitrification pathway is the operational failure mode: NH₂Cl hydrolyzes to NH₃ + HOCl (slow), nitrifying bacteria in biofilms oxidize NH₃ → NO₂⁻ → NO₃⁻, consuming the chloramine residual and producing nitrite — acute toxicity concern at high levels and loss of the residual that protects the water. Control strategies are chemical: maintain chloramine residual >~2 mg/L (buffer against decay), keep pH ~8–8.5 (slows nitrification), limit water age, and apply periodic free-chlorine "burns" to suppress nitrifying biofilms. The chemistry is the same nitrification as in §6 but occurring at ng–μg/L concentrations in pipe biofilms over weeks — a reminder that distribution-system water quality is a different chemical problem than plant-effluent quality.

**(l) Worked example — coagulation jar-test optimization.** Jar tests determine the optimal coagulant dose empirically because the mechanism is multi-pathway: charge neutralization (dominant at low dose, ~stoichiometric with colloid charge), adsorption and enmeshment in the Al(OH)₃ floc (dominant at higher dose — the "sweep floc" mechanism), and NOM complexation (consumes coagulant, forms dissolved Al–NOM complexes that are harder to remove). A typical optimization: raw water turbidity 50 NTU, NOM 3 mg/L as DOC, alkalinity 80 mg/L as CaCO₃ → alum dose ~20–40 mg/L with pH adjustment to ~6.8–7.2; ferric chloride ~15–30 mg/L at pH ~5.5–6.5. The alkalinity consumption (~0.5 mg/L CaCO₃ per mg/L alum) means a 30 mg/L alum dose consumes ~15 mg/L alkalinity — acceptable at 80 mg/L but limiting at 30 mg/L, which is why low-alkalinity waters need pre-alkalization (lime or soda ash) before alum coagulation. The worked point: coagulant selection is a speciation-and-charge problem — the optimal dose is set by the water's colloid charge and NOM content, not by a fixed formula, which is why jar tests remain the standard despite decades of modeling attempts.

**(m) Worked example — breakpoint chlorination stoichiometry.** Adding chlorine to water containing ammonia proceeds through chloramine formation: NH₃ + HOCl → NH₂Cl + H₂O; NH₂Cl + HOCl → NHCl₂ + H₂O; NHCl₂ + HOCl → NCl₃ + H₂O — each successive oxidation consumes one HOCl per N. Continued free-chlorine addition then oxidizes the chloramines to N₂: overall approximately 2NH₃ + 3HOCl → N₂ + 3H₂O + 3HCl (atom/charge balance: 2N=2N, 3Cl=3Cl... check H: left 6+3=9? — NH₃ has 3H each =6, HOCl has 1H each=3 → 9; right 3H₂O=6 + 3HCl=3 → 9 ✓; O: 3=3 ✓; charge 0=0 ✓). The mass ratio: 3 mol HOCl (3×52.46 g as Cl₂-equivalent... HOCl MW 52.46) per 2 mol NH₃-N (2×14) → Cl₂ demand = 3 mol Cl₂ per 2 mol N → 3×70.9/(2×14) = 212.7/28 ≈ 7.6 g Cl₂ per g NH₃-N — the classic ~7.6:1 breakpoint ratio (some references give 6.8–7.6 depending on whether N₂ or other products dominate; chlorate/nitrate side-reactions raise it). Worked example: secondary effluent with 25 mg/L NH₃-N would need ~190 mg/L free chlorine to reach breakpoint — far beyond practical doses — which is why breakpoint chlorination is used only for ammonia-rich industrial wastes or nitrification pretreatment, while municipal plants use combined chloramination (dose ~2–5 mg/L Cl₂ forming NH₂Cl, the "combined residual" of §5.4) because it is ~10× cheaper and produces fewer DBPs than free-chlorine breakpoint. The chlorine demand sequence is also why ammonia must be removed *before* free-chlorine disinfection in potable reuse trains — residual ammonia would consume the disinfectant.

**(n) Worked example — lime softening stoichiometry and sludge.** Temporary hardness (Ca(HCO₃)₂ + Mg(HCO₃)₂) is removed by adding Ca(OH)₂ (or NaOH/CaO): Ca(HCO₃)₂ + Ca(OH)₂ → 2CaCO₃(s) + 2H₂O. Worked example: raw water hardness 150 mg/L as CaCO₃, all temporary, alkali 200 mg/L as CaCO₃ (sufficient buffer). Moles: hardness 150/100.09 ≈ 1.5 mmol/L as CaCO₃-equivalents; Ca(OH)₂ dose = 1.5 mmol/L × 74.09 g/mol ≈ 111 mg/L (order-of-magnitude; Mg(HCO₃)₂ component needs a different dose because Mg(OH)₂ precipitation also consumes lime — roughly +50 % for equal Mg hardness). Precipitate: 1.5 mmol/L CaCO₃ × 100.09 g/mol ≈ 150 mg/L sludge solids (before hydrate water) — i.e., sludge mass ≈ hardness removed, the mass-balance check. Post-treatment residual hardness depends on CaCO₃ solubility at the elevated pH (~pH 10) — excess lime keeps Ca²⁺ low via common-ion effect, but at pH >10.2 Mg(OH)₂ redissolves as Mg(OH)₃⁻/Mg(OH)₄²⁻ (amphoteric) — the classic over-liming failure mode. The economics: lime softening consumes ~100–200 kg chemical per 100 m³ for moderate hardness — feasible for small/high-hardness supplies, uneconomic for large municipal supplies, which is why ion exchange and RO dominate large-scale softening today.

**(o) Worked example — activated-sludge F/M, HRT, and oxygen demand.** Design a small activated-sludge plant: Q = 10,000 m³/d, influent BOD₅ = 250 mg/L, effluent target 20 mg/L, MLVSS X = 2,500 mg/L, HRT t = 8 h. Check F/M = Q·S₀/(V·X) = S₀/(X·t) = 250 mg/L /(2500 mg/L × 0.333 d) = 0.30 kg BOD/kg VSS·d — inside the typical domestic-wastewater range 0.2–0.6 kg/kg·d. Oxygen demand: carbonaceous ≈ 1.0–1.5 kg O₂ per kg BOD removed → 230 mg/L × 10,000 m³/d = 2,300 kg BOD/d removed × ~1.2 ≈ 2,800 kg O₂/d; nitrification adds ~4.6 × TKN-nitrified (say 35 mg/L NH₄⁺-N → ~160 kg/d → +740 kg O₂/d); endogenous respiration adds ~0.5–1.0 kg O₂/kg VSS·d on the ~8,300 kg VSS inventory (10,000 m³/d × 0.333 d × 2500 g/m³ = 8,333 kg VSS) ≈ 4,000–8,000 kg/d?? — that overestimates; the correct basis is oxygen uptake rate measured by OUR tests (~10–30 mg O₂/g VSS·h peak, ~5–15 average) → ~2,000–8,000 kg O₂/d total — order-of-magnitude consistent. Air supply: air at ~1.8 kg O₂/kg air? — air is ~23 wt% O₂, density 1.29 kg/m³ → 0.30 kg O₂/m³ air → for ~4,000 kg O₂/d ≈ 13,300 m³ air/d ≈ 9 m³/min — the aeration blower sizing. The worked point: aeration energy is the plant's largest electrical load (~50–70 % of plant energy), which is why fine-bubble diffusers (higher OTE ~15–30 % vs coarse bubble ~5–10 %) and DO control (not constant aeration) are the standard efficiency measures — the stoichiometry fixes the O₂ demand, engineering fixes the cost of delivering it.

**(p) Worked example — trickling-filter organic loading and nitrification capacity.** Fixed-film systems are sized on surface/volume organic loading rather than F/M. For a trickling filter treating 10,000 m³/d at BOD₀ = 250 mg/L: organic load = 2,500 kg BOD/d. At a typical loading of 0.3 kg BOD/m³·d (volumetric, order-of-magnitude; rock filters run ~0.1–0.5, plastic media higher): media volume ≈ 8,300 m³ — versus the ~3,300 m³ activated-sludge tank of §9(o) — illustrating why fixed-film needs ~2.5× the footprint but ~half the energy (no aeration blowers; natural draft + recirculation). Nitrification on trickling filters is limited by oxygen transfer through the biofilm: nitrifier areal rates ~0.2–0.5 g NH₄⁺-N/m²·d on mature biofilm (order-of-magnitude) mean full nitrification of 35 mg/L N needs substantial media area — typically achieved in two-stage (carbon oxidation then nitrification) filters or high-rate plastic media with forced aeration. The chemical lesson is that fixed-film and suspended-growth systems solve the same stoichiometry (§6.2) with different mass-transfer engineering: biofilm thickness (~100–500 μm active zone) creates internal O₂ gradients that both protect nitrifiers from carbon-oxidizer competition and limit their total activity — the same diffusion-vs-reaction trade-off as in catalyst pellets.

**(q) Worked example — chemical phosphorus removal with alum.** After biological treatment, residual soluble P (~2–5 mg/L as P) can be precipitated with alum: Al³⁺ + PO₄³⁻ → AlPO₄(s) (plus Al(OH)₃ sweep floc for particulate P). Molar stoichiometry for soluble reactive P removal to <0.5 mg/L is typically ~1.5–2.5 mol Al per mol P (order-of-magnitude; jar-test determined — the excess Al forms Al(OH)₃ that enmeshes colloidal P). Worked example: effluent 4 mg/L PO₄-P → remove 3.5 mg/L = 3.5/31 ≈ 0.113 mmol P/L → Al needed ≈ 0.17–0.28 mmol/L ≈ 4.6–7.6 mg Al/L → as Al₂(SO₄)₃·14H₂O (MW ~594, 9.3 % Al... alum is ~17 % Al₂O₃ ≈ 9 % Al): ~50–85 mg/L alum. Alkalinity consumption: Al³⁺ + 3HCO₃⁻ → Al(OH)₃ + 3CO₂ consumes ~0.5 eq alkalinity per mmol Al → ~4–8 mg/L CaCO₃-equivalent — acceptable unless alkalinity is already low. The sludge penalty: AlPO₄ + Al(OH)₃ adds ~1.5–2.5 kg dry solids per kg P removed — significant in sludge-handling economics, which is why EBPR (biological P removal, §6.2) is preferred where it can be maintained, with chemical removal as the polishing or backup step. Ferric chloride works similarly (FePO₄ + Fe(OH)₃) and adds the benefit of simultaneous coagulant reuse upstream — the same speciation chemistry as §5.1 coagulation, applied to dissolved rather than colloidal P.

**(r) Worked example — sedimentation overflow-rate design.** Primary clarifiers are sized on surface overflow rate (SOR): the upflow velocity below which settleable particles are captured — v₀ > SOR. Design SOR ≈ 1.0–1.5 m³/m²·h (≈25–35 m³/m²·d) for primary treatment of municipal sewage (order-of-magnitude; varies with floc characteristics and tube-plate vs. conventional design). For Q = 10,000 m³/d: required area = 10,000/35 ≈ 285 m² → a ~17×17 m basin (plus depth ~3–4 m for sludge storage). Check a particle: a 100 μm sand grain (ρ_s = 2650, particle ρ ≈ 1650 kg/m³ in water... use Δρ ≈ 1650) has Stokes velocity v = g·Δρ·d²/(18μ) = 9.81×1650×(1e-4)²/(18×1e-3) ≈ 9.81×1650×1e-8/0.018 ≈ 9×10⁻³ m/s ≈ 32 m/h — vastly above SOR, captured instantly. A 10 μm floc (Δρ ~50 kg/m³, hindered settling): v ≈ 9.81×50×1e-10/0.018 ≈ 2.7×10⁻⁶ m/s ≈ 0.01 m/h — below SOR, escapes — which is why primary removal is ~50–60 % TSS not 100 %, and why flocculation upstream (§5.1) is the lever that makes colloids settle: it converts 1 μm particles into 100 μm flocs whose Stokes velocity is 10⁴× higher (v ∝ d²). The overflow-rate concept also explains why SOR — not detention time alone — is the design variable: a basin can have 2 h detention but if SOR is exceeded during peak flow, solids wash out (the "solids carryover" failure mode of §6.1).

**(s) Worked example — Langelier index for finished-water corrosion control.** The Langelier saturation index predicts whether water will precipitate or dissolve CaCO₃ scale: LI = pH_actual − pH_s (positive → scale-forming/protective, negative → corrosive/dissolving). pH_s is computed from Ca²⁺, alkalinity, temperature, and TDS (standard tables/nomographs). Worked example: finished water with Ca = 60 mg/L as CaCO₃, alkalinity = 100 mg/L as CaCO₃, T = 15 °C, TDS = 250 mg/L → pH_s ≈ 8.0–8.2 (table value, order-of-magnitude) → if actual pH = 7.4: LI = 7.4 − 8.1 = −0.7 → undersaturated → corrosive to lead/copper pipes and cement mortar — the chemistry behind the §7 distribution-system corrosion discussion. Utilities target LI ≈ −0.2 to +0.5 for a slight positive scale that passivates pipes without excessive tuberculation; aggressive correction (lime or soda ash addition to raise pH/alkalinity, or orthophosphate inhibitor per §7/Flint case) shifts speciation: raising pH converts free CO₂ to HCO₃⁻, raises alkalinity, and increases CaCO₃ saturation — the same carbonic-acid equilibria as §3.1, now applied to pipe-wall protection rather than soil. The caution: LI is a bulk-water index — it does not account for chloride/sulfate ratio (which drives pitting even at positive LI) or for the disinfectant residual's own corrosion contribution — which is why modern corrosion control combines LI monitoring with orthophosphate dosing and pipe-material assessment, not LI alone.

**(t) Worked example — sludge production and dewatering mass balance.** For the §9(o) plant: influent BOD₅ 250 → effluent 20 mg/L removes 2,300 kg BOD/d. Sludge production: secondary sludge ≈ 0.6–0.8 kg dry solids per kg BOD removed (biomass yield Y ≈ 0.5–0.6 kg VSS/kg BOD minus endogenous decay, plus inorganic solids) → ~1,400–1,800 kg DS/d; primary sludge adds ~0.4–0.5 kg per kg BOD removed upstream (~50–60 % of influent BOD ≈ 130 mg/L → ~1,300 kg/d raw, but primary sludge is ~5–8 % solids after thickening → contributes ~100–200 kg DS/d equivalent... the standard rule-of-thumb for combined primary+secondary sludge is ~0.8–1.2 kg DS per kg BOD removed total) → total ≈ 2,500–3,000 kg DS/d ≈ 2.5–3 t/d dry solids for a 10,000 m³/d plant — the canonical ~0.3 kg DS per m³ wastewater figure. Dewatering to ~20 % cake: 3,000 kg ÷ 0.20 = 15,000 kg ≈ 15 m³/d cake (density ~1.05 → ~14 m³) — the truckload-scale daily output that makes sludge disposal a major OPEX line. Polymer (polyacrylamide) dose ~3–8 kg per tonne DS → ~10–25 kg/d — small mass but significant cost. The mass balance closes the plant's material flow: what goes in as wastewater BOD/TSS must leave as effluent, sludge cake, or gas (digester CH₄) — and the §6.4 digestion step converts ~30–50 % of sludge volatile solids to biogas, reducing cake mass accordingly. This is why "the plant treats water" is only half the story: the chemical engineering problem is equally about where the solids end up.

## 10. Applications

Municipal drinking water and wastewater; industrial wastewater pretreatment; decentralized/on-site systems; emergency water treatment; ballast water treatment; aquarium/hydroponic water chemistry; swimming pool chemistry (chlorine/pH control — same equilibria).

### Case studies

- **John Snow and the Broad Street pump (1854).** The foundational epidemiological case: a cholera outbreak in London's Soho was traced by mapping cases to a single water pump on Broad Street; removing the pump handle ended the outbreak before the Vibrio cholerae organism was identified (Koch, 1883). The chemical content is indirect but real — the pump water was contaminated by cesspit infiltration into the shallow well, delivering the pathogen dose directly; the neighboring Lambeth waterworks had recently switched to upstream Thames intakes, providing a natural experiment in water-source quality. Snow's work established that water chemistry (source protection, not just treatment) is a public-health variable — the ancestor of the multi-barrier approach now standard in water safety.
- **Milwaukee Cryptosporidium outbreak (1993).** ~400,000 people were infected when Cryptosporidium oocysts passed through a filtration plant whose coagulation/filtration had been compromised — the largest waterborne-disease outbreak in US history. The chemical lesson was that chlorine, the standard disinfectant, is ineffective against Cryptosporidium (its thick oocyst wall resists HOCl penetration); the response drove regulatory change mandating filtration for surface-water supplies and accelerated UV disinfection adoption — UV damages oocyst DNA directly, bypassing the chemical-resistance problem entirely. The case is the canonical example of a pathogen exploiting a chemical blind spot in the treatment train.
- **Flint, Michigan lead crisis (2014–16).** A switch to a more corrosive water source without orthophosphate corrosion control caused lead to leach from aging pipes and solder — child blood-lead levels rose sharply. The chemistry is speciation + inhibition: low-alkalinity, low-pH water with high chloride/sulfate and no phosphate inhibitor dissolved Pb²⁺/Pb(OH)⁺ from service lines; the remedy was re-adding orthophosphate (forming Pb₅(PO₄)₃Cl/Pb₃(PO₄)₂ scale) and corrosion-control pH/alkalinity adjustment, plus eventual pipe replacement. The case is now the standard teaching example of why corrosion control is a *chemical* requirement — the water was legally compliant with all MCLs while being corrosive, because lead has no MCLG-zero enforcement at the tap until it leaches.
- **Singapore NEWater and Orange County GWRS — potable reuse chemistry.** Both demonstrate that wastewater can be treated to drinking-water quality by multi-barrier chemistry: microfiltration/ultrafiltration (physical sieving) → reverse osmosis (removes dissolved ions/organics/PFAS partially) → UV/H₂O₂ advanced oxidation (destroys trace organics and provides disinfection) → final chlorination. The chemistry challenge is not the big constituents (BOD, nutrients — easily removed biologically) but the trace micropollutants: pharmaceuticals, PFAS, and disinfection byproducts require the AOP/RO barrier, and the energy cost of RO (~2–4 kWh/m³) is the dominant operating expense. The cases establish that water chemistry's frontier is the ng/L contaminant regime — where analytical detection, not treatment capacity, is often the limiting constraint.
- **Philadelphia Legionnaires' disease outbreak (1976).** The incident that named the disease: ~221 deaths among attendees of an American Legion convention, traced to aerosolized Legionella pneumophila from the hotel cooling tower. The chemistry is biofilm ecology + aerosol physics: Legionella thrives in warm (25–42 °C), stagnant water with biofilms and amoebae (which serve as replication hosts); cooling towers generate respirable aerosols (<5 μm droplets) that carry the bacteria deep into lungs. The case drove modern water-management requirements for cooling towers (biocide treatment, drift eliminators, maintenance protocols) and established that "water treatment" includes the engineered water systems (HVAC, plumbing, decorative fountains) beyond municipal supplies — a systems-chemistry lesson that building water is part of the treatment boundary.
- **Arsenic in Bangladesh tube wells.** Beginning in the 1970s–80s, millions of tubewells were drilled into Holocene alluvial aquifers to replace microbially contaminated surface water — solving one public-health problem while creating another: naturally occurring geogenic arsenic (As(III)/As(V)) mobilized by reductive dissolution of Fe oxides under anaerobic aquifer conditions reached concentrations orders of magnitude above the 10 μg/L WHO guideline. The chemistry is the same pe–pH speciation as everywhere else: As(III) as neutral H₃AsO₃ is more mobile and more toxic than As(V) as H₂AsO₄⁻/HAsO₄²⁻, and both are controlled by Fe-oxide sorption which is pH- and redox-dependent. Mitigation required analytical mapping (field test kits, then ICP-MS surveys), alternative sources, and treatment (coagulation with iron/alum, or adsorption media) — the largest mass human exposure to a geogenic contaminant in history, and a case study in how solving one water-chemistry problem can create another.
- **Walkerton, Ontario — E. coli outbreak from well contamination (2000).** After heavy rain, manure-laden runoff entered a shallow municipal well (Well 5); the operator, aware of the risk, did not report the contamination and the plant's chlorination was inadequate for the bacterial load — ~2,300 people became ill and 7 died from E. coli O157:H7. The chemical lesson is a multi-barrier failure: source protection (wellhead separation from agricultural land — violated by ~100 m setback vs. the required distance), treatment (chlorine demand from turbidity exceeded the dose), and monitoring (the utility had switched to a "test-and-adjust" regime trusting operator judgment over continuous monitoring). The subsequent Walkerton Commission produced one of the most cited water-safety reports in North America — the Canadian Drinking Water Safety Act and Ontario's regulation now mandate risk-based source-water protection plans, certified operator training, and continuous turbidity/chlorine monitoring. It is the canonical case that treatment alone cannot compensate for a compromised source — the same multi-barrier logic as Snow's Broad Street pump, updated for bacterial pathogens and modern regulation.
- **Washington DC lead-in-water crisis (2001–2004).** DC Water changed disinfection from free chlorine to chloramine in 2000; chloramine is less corrosive to lead pipes in theory, but the utility simultaneously reduced orthophosphate corrosion inhibitor and used a water source (Potomac River) with different chemistry. Lead service lines leached Pb into tap water at levels far above the 15 ppb action level — children in some neighborhoods had elevated blood-lead levels. The chemical complexity: chloramine itself is not the sole cause — the combination of lower orthophosphate, higher chloride/sulfate ratios in the new source, and distribution-system disturbances (main breaks releasing particulate lead) created conditions where lead solubility rose. The remedy was multi-pronged: re-adding orthophosphate (forming Pb₅(PO₄)₃Cl scale per §7), pH/alkalinity optimization, accelerated lead service-line replacement, and public notification. The case established that "safe" disinfection chemistry cannot be evaluated in isolation — the full water-chemistry matrix (disinfectant speciation, corrosion inhibitors, source-water ions, pipe materials) determines lead release.
- **Detroit water shutoffs and Legionella (2014–2016).** As part of fiscal crisis management, Detroit shut off water to ~27,000 homes for non-payment; stagnant water in disconnected plumbing created ideal Legionella growth conditions — a 2014–15 cluster of Legionnaires' disease cases was linked to the shutoffs. The chemistry is biofilm ecology at household scale: stagnant warm water, residual disinfectant depleted, biofilms on pipe surfaces harboring Legionella and its amoeba hosts — the same mechanism as the Philadelphia 1976 cooling-tower outbreak (§10 case studies), but in residential plumbing rather than engineered water systems. The case demonstrates that water chemistry does not stop at the meter: shutoffs, low-flow fixtures, and dead legs all create the stagnant, warm, low-residual conditions that Legionella exploits — a systems-chemistry lesson that water management policy (affordability programs, minimum-flow requirements, flushing protocols) is as much a public-health tool as treatment chemistry.

## 11. Safety and regulatory chemistry

- Disinfection byproducts (THMs, HAAs) are regulated carcinogens/suspect carcinogens; chlorine gas is acutely toxic — safe handling/storage protocols are mandatory (reference Chlorine Institute guidance).
- Nitrification in distribution systems produces nitrite — acute toxicity at high levels.
- Lead/copper corrosion: low-pH or low-alkalinity water corrodes lead pipes/solder (the Flint, Michigan crisis, 2014–16); orthophosphate corrosion control is the standard remedy.
- Cryptosporidium outbreaks (Milwaukee 1993, ~400,000 ill) drove filtration requirements.
- PFAS and emerging contaminants lack MCLs in many jurisdictions — regulatory lag.
- Operator safety: confined spaces, H₂S in sewers, chlorine dioxide generation hazards.

## 12. Frontier research

- PFAS destruction in water treatment: electrochemical oxidation, plasma, supercritical water — energy-intensive but being piloted.
- Microplastic removal and characterization in treatment plants.
- Advanced sensors and online monitoring (UV-Vis, fluorescence, qPCR) for real-time water quality.
- AI-assisted process optimization for energy and chemical reduction.
- Potable reuse expansion and public-acceptance research.
- Nature-based solutions: constructed wetlands for nutrient removal, bioretention for stormwater.
- Resource recovery: struvite (MgNH₄PO₄·6H₂O) precipitation for phosphorus recovery; nutrient recovery from wastewater as fertilizer.
- Anammox (anaerobic ammonium oxidation): NH₄⁺ + NO₂⁻ → N₂ + 2H₂O — energy-saving nitrogen removal being commercialized.

## 13. Cross-disciplinary connections

Aquatic chemistry (D044) for natural water equilibria; environmental chemistry (D041) for fate; soil chemistry (D076) for infiltration/runoff; biochemistry (D031) for microbial processes; chemical engineering for process design; public health for epidemiology and regulation; materials science for membranes and sorbents.

## 14. Synthesis — water as a managed chemical system

Water chemistry treats water not as H₂O but as a reactive chemical matrix: a dilute electrolyte solution whose acidity, redox, and dissolved-species inventory are continuously altered by biology, geology, and human activity. Treatment is the engineering counterpart — a sequence of unit operations that exploit specific chemical properties (charge, solubility, redox potential, biological susceptibility) to produce water that is safe, stable, and acceptable. The same equilibria that govern a mountain stream govern a treatment plant; only the timescale and the target concentration change.

## 15. Glossary

- **Alkalinity**: conservative acid-neutralizing capacity, primarily HCO₃⁻/CO₃²⁻.
- **CT**: disinfectant residual × contact time, the disinfection credit metric.
- **HOCl/OCl⁻**: hypochlorous acid/hypochlorite; the active chlorine species.
- **THMs/HAAs**: trihalomethanes/haloacetic acids — chlorination byproducts.
- **Chloramines**: NH₂Cl/NHCl₂ formed from chlorine + ammonia.
- **BOD/COD**: biochemical/chemical oxygen demand.
- **Nitrification/denitrification**: NH₄⁺→NO₃⁻/NO₃⁻→N₂ biological nitrogen transformations.
- **EBPR**: enhanced biological phosphorus removal via PAOs.
- **Anammox**: anaerobic ammonium oxidation to N₂.
- **Struvite**: MgNH₄PO₄·6H₂O, phosphorus-recovery precipitate.
- **RO/NF**: reverse osmosis/nanofiltration membranes.
- **Schulze–Hardy rule**: higher-valent ions are more effective coagulants.
- **DLVO theory**: colloid stability from van der Waals attraction + electrostatic repulsion.
- **Breakpoint chlorination**: Cl₂ dose at which all ammonia is oxidized to N₂; theoretical ~7.6 mg Cl₂/mg NH₃-N.
- **Lime-soda softening**: chemical hardness removal as CaCO₃/Mg(OH)₂; lime for temporary, soda ash for permanent hardness.
- **EBPR/PAO**: enhanced biological phosphorus removal by phosphate-accumulating organisms.
- **Alum**: Al₂(SO₄)₃·14H₂O coagulant; consumes ~0.5 mg/L CaCO₃ alkalinity per mg/L dose.

## 16. Major equations and reactions (quick reference)

| ID | Equation / Reaction | Context |
|----|--------------------|---------|
| EQN-1 | CO₂ + H₂O ⇌ H⁺ + HCO₃⁻ ⇌ 2H⁺ + CO₃²⁻ | carbonate buffer system |
| EQN-2 | Cl₂ + H₂O ⇌ HOCl + H⁺ + Cl⁻ | chlorine hydrolysis |
| EQN-3 | HOCl ⇌ H⁺ + OCl⁻ (pKₐ ≈ 7.5) | chlorine speciation vs. pH |
| EQN-4 | NH₃ + HOCl → NH₂Cl + H₂O | monochloramine formation |
| EQN-5 | O₃ + H₂O → 2•OH + O₂ (OH⁻-initiated) | ozone decomposition |
| EQN-6 | Fe³⁺ + 3HCO₃⁻ → Fe(OH)₃ + 3CO₂ | simplified coagulation |
| EQN-7 | NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O | nitrification |
| EQN-8 | 2NO₃⁻ + 12H⁺ + 10e⁻ → N₂ + 6H₂O | denitrification |
| EQN-9 | CH₃COOH → CH₄ + CO₂ (methanogenesis) | anaerobic digestion |
| EQN-10 | HOCl + NOM → THMs/HAAs (complex mixture) | disinfection byproduct formation |
| EQN-11 | 2NH₃ + 3Cl₂ → N₂ + 6HCl | breakpoint chlorination (~7.6 mg Cl₂/mg NH₃-N theoretical) |
| EQN-12 | Ca(HCO₃)₂ + Ca(OH)₂ → 2CaCO₃(s) + 2H₂O | temporary-hardness removal, lime-soda softening |
| EQN-13 | Mg²⁺ + NH₄⁺ + PO₄³⁻ + 6H₂O → MgNH₄PO₄·6H₂O(s) | struvite phosphorus recovery |
| EQN-14 | BOD(t) = L(1 − e^(−kt)), k ≈ 0.23·1.047^(T−20) d⁻¹ | BOD kinetics, 20 °C basis |

## 17. Bibliography (foundational sources)

- Snoeyink, V. L. & Jenkins, D., *Water Chemistry*, Oxford University Press — standard water-chemistry text.
- Benjamin, M. M., *Water Chemistry*, Waveland — comprehensive equilibrium/kinetics treatment.
- AWWA (American Water Works Association) manuals: *Water Treatment: Principles and Design*, *Wastewater Treatment: Concepts and Design* — engineering references.
- Metcalf & Eddy, *Wastewater Engineering: Treatment and Reuse*, 5th ed., McGraw-Hill — standard wastewater text.
- USEPA Surface Water Treatment Rule and Stage 2 DBP Rule — regulatory anchors for CT and byproduct limits.
- WHO, *Guidelines for Drinking-water Quality*, 4th ed. — international health-based guidance.
- EU Directive (EU) 2020/2184 on the quality of water intended for human consumption — current EU framework.
- Tchobanoglous, G. et al., *Integrated Wastewater Management*, McGraw-Hill — resource-recovery perspective.
- Note: numeric values (CT tables, dose ranges, removal percentages) are order-of-magnitude anchors and must be verified against current regulatory/technical sources before republication.
