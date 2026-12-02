---
title: "D076 — Agricultural and Soil Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D076_agricultural_soil_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D076 — Agricultural and Soil Chemistry

- Domain ID: D076
- Department: XVI — Environmental, Agricultural and Food Chemistry
- Version: 0.4
- Created: 2026-11-24
- Last revised: 2026-11-25 (v0.4 deepening: additional worked examples — ESP/dispersion threshold, Al³⁺ hydrolysis speciation, elemental-S acidification, P-sorption capacity, K saturation, N-mineralization budget — and case studies — tile-drain nitrate and Gulf hypoxia, cerrado subsoil liming, Aral Sea secondary salinization — added)
- Authoring agent: P
- Status: draft
- Cross-references: D041 (Environmental Chemistry), D044 (Aquatic Chemistry), D057 (Colloid Chemistry), D059 (Adsorption/Porous Materials), D078 (Pesticides and Agrochemicals), D080 (Water Chemistry), D031 (Biochemistry), D049 (Green Chemistry)

## 1. Definition and scope

Soil is the thin, chemically active solid–solution–gas interphase on which terrestrial ecosystems depend. Agricultural and soil chemistry concerns the chemical constitution of the pedosphere, the transformations and transport of elements and compounds within it, and the engineered interventions — liming, fertilization, amendment, drainage — that steer those transformations for crop production. Its core questions are: which reactions control nutrient availability at the plant root; how does water speciation (pH, redox, complexation) determine solubility and mobility; and how do anthropogenic inputs interact with soil organic matter, clays, and microbiology?

The field sits at the intersection of geochemistry (D042), colloid and surface chemistry (D057–D059), and biogeochemistry. Its quantitative language is the equilibrium speciation of a multi-phase, non-ideal medium — far harder than a dilute aqueous solution, because solids exchange, microbiology dominates many rates, and the "solvent" is often a gel-like mixture of minerals and humic materials.

## 2. Historical development

- **Late 19th century**: Justus von Liebig's mineral-nutrition doctrine (1840s) established that plants require inorganic nutrients (N, P, K, S, Ca, Mg, Fe and trace elements), displacing the "humus is the food" theory. The ensuing mineral-fertilizer industry followed Liebig's stoichiometric insight.
- **1880s–1920s**: Sergei Winogradsky and others established nitrogen-cycling microorganisms; J.B. Boussingault measured soil nitrogen balances; G. Warington demonstrated nitrate loss on limed soils. Haber–Bosch ammonia synthesis (c. 1909–1913) converted the biological nitrogen constraint into a chemical-industrial one.
- **1920s–1940s**: USDA soil chemists (T. Lowry Nelson, C. Samuel Piper) developed pH–availability concepts; the "Truog liming method" and base-saturation terminology date from this era.
- **1940s–1970s**: Radioisotope tracers (e.g., 32P, 15N) quantified nutrient turnover; the idea of buffer capacity (fractional acidity) was formalized; nitrogen-fixation energetics and ATP-linked processes were clarified by biochemistry.
- **1980s–present**: Speciation models (GEOCHEM, MINTEQ), reactive-transport simulation, molecular studies of rhizosphere processes, and precision-agriculture sensor networks. The field is now a coupled chemical–biological–hydrological modeling enterprise (see §13).

## 3. Mathematical and physical foundations

### 3.1 Soil solution and exchange equilibria

Soil water is a concentrated electrolyte solution (ionic strength often 0.01–0.1 M, up to ~1 M in saline soils). Its pH is controlled by a heterogeneous set of proton donors and acceptors: carbonic acid, organic acids (humic, fulvic), exchangeable Al³⁺/Al-hydroxo species, and Al-hydroxysulfate minerals. Typical soil pH ranges 3.5–10; most crop nutrition occurs near pH 6.0–7.0.

The carbonic acid system:

  CO₂(aq) + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻ ⇌ 2H⁺ + CO₃²⁻

with apparent first pK (pK_a1 ≈ 6.35 including dissolved CO₂ as H₂CO₃*) and pK_a2 ≈ 10.33 at 25 °C, 0 ionic strength. Soil pCO₂ is typically 10–100× the atmosphere (~10⁻⁴ to 10⁻³ atm), so dissolved inorganic carbon is mostly HCO₃⁻ above pH ~6 and H₂CO₃* below it.

### 3.2 Cation exchange

Clay minerals and organic matter carry permanent (lattice-substitution) and pH-dependent (edge, humic) negative charges, compensated by exchangeable cations:

  Soil–X₂ + Ca²⁺ ⇌ Soil–Ca + 2M⁺      (equilibrium governed by Gapon or Gaines–Thomas conventions)

Cation exchange capacity (CEC) is expressed in cmol_c kg⁻¹ (centimoles of charge per kg). Typical ranges (order-of-magnitude): kaolinitic soils ~5–15; illitic/montmorillonitic soils ~20–40; humic soils higher (unverified — values depend strongly on organic matter content and methodology). Base saturation = (exchangeable Ca+Mg+K+Na)/CEC × 100 %.

The Gapon convention writes exchange as:

  K_G = [exch–Ca^0.5][M⁺]/([exch–M][Ca²⁺]^0.5)

while Gaines–Thomas uses equivalent fractions; the conventions differ numerically and models rarely convert cleanly between them — a documented practical pitfall.

**Worked example — CEC, base saturation, and lime requirement.** A silt-loam soil is reported (ammonium-acetate method, pH 7) to have exchangeable Ca²⁺ = 8.0 cmol_c kg⁻¹, Mg²⁺ = 2.0, K⁺ = 0.4, Na⁺ = 0.4 cmol_c kg⁻¹, and titratable acidity = 4.2 cmol_c kg⁻¹ (as CaCO₃-equivalent charge). Then CEC = sum of exchangeable bases + titratable acidity = 8.0+2.0+0.4+0.4+4.2 = 15.0 cmol_c kg⁻¹, and base saturation = (8.0+2.0+0.4+0.4)/15.0 × 100 % = 72 %. Note the operational circularity: the ammonium-acetate CEC measures sites occupied by the displacing ion at the soil's own pH, so acidic soils underestimate the *potential* CEC that exists at pH 7; conversely BaCl₂-TEA at pH 8.2 gives the higher potential value. A liming material's neutralizing power is expressed as calcium-carbonate equivalent (CCE): pure CaCO₃ has CCE = 100 %; CaO has CCE ≈ 179 % (2 mol H⁺ per mol, molar mass 56 vs 100); Ca(OH)₂ ≈ 135 % (Ca(OH)₂ + 2H⁺ → Ca²⁺ + 2H₂O; MW 74, two charges → effective 2·100/74 ≈ 135); dolomitic lime (CaMg(CO₃)₂) adds Mg but neutralizes ~2 mol H⁺ per mol formula unit. The *lime requirement* to reach a target pH is the sum of exchangeable acidity (titratable acidity above), modified by soil-buffer index: sandy soils need roughly 1 t ha⁻¹ CaCO₃ per cmol_c kg⁻¹ acidity for ~0.3 pH unit change... more precisely, buffer-index equations (e.g., SMP or Shoemaker–McLean–Pratt) predict ΔpH from lime rate as LR = B × (pH_target − pH_initial), where B is a soil-specific buffer coefficient (cmol_c kg⁻¹ per pH unit, typically 1–10 for mineral soils). A worked estimate: titratable acidity 4.2 cmol_c kg⁻¹ spread over a 20 cm plow layer (~2.4 × 10⁶ kg soil ha⁻¹) = 10.1 × 10⁶ cmol charge ha⁻¹ = 101 kmol charge ha⁻¹ → ÷2 = 50.4 kmol CaCO₃-equivalent × 100 g/mol ≈ 5.0 t CaCO₃ ha⁻¹ for *complete* neutralization; in practice only the acidity titratable within the target pH window (typically pH 6–6.5 for most crops) needs neutralizing, so real recommendations are lower — buffer-index equations (e.g., SMP or Shoemaker–McLean–Pratt) predict ΔpH from lime rate via LR = B × ΔpH with B a soil-specific buffer coefficient (cmol_c kg⁻¹ per pH unit, typically ~1–10 for mineral soils). The compact agronomic rule of thumb is LR [t CaCO₃ ha⁻¹] ≈ acidity [cmol_c kg⁻¹] × ~1.2 for a 20 cm mineral soil (before the target-pH correction). These figures are illustrative; real recommendations use calibrated soil-test tables (e.g., regional extension tables) rather than hand calculation.

**Worked example — Gapon exchange prediction.** For a Ca–Na exchange soil, assume the Gapon selectivity K_G ≈ 0.015 (L mmol⁻¹)^0.5 typical for montmorillonite–Ca/Na (order-of-magnitude; varies by clay and ionic strength). With solution Na⁺ = 20 mmol L⁻¹, Ca²⁺ = 5 mmol L⁻¹, and exchangeable Na fraction ESR = NaX/(CaX+NaX):

  ESR ≈ K_G × [Na⁺]/√[Ca²⁺] = 0.015 × 20/√5 ≈ 0.134

(the Gapon equation is written so that ESR ≈ K_G·[Na⁺]/[Ca²⁺]^0.5 — check units and convention before numerical use; K_G values are empirical and convention-dependent.) At ESR ≈ 0.13, SAR = 20/√(5/2) ≈ 12.6 — near the dispersion threshold (~SAR 13), consistent with the well-known correlation that SAR ≈ 10 × ESR^0.5... the empirical relation SAR ≈ 1.475·ESR/(1+0.0147·ESR)^0.5 is the USDA-salinity-lab form; the practical point is that exchangeable Na fraction, not solution Na concentration alone, predicts dispersion.

### 3.3 Phosphate speciation and fixation

Phosphate in soil solution exists as H₂PO₄⁻, HPO₄²⁻, and PO₄³⁻ (pK_a2 ≈ 7.2, pK_a3 ≈ 12.3), plus Al/Fe phosphates and Ca phosphates on solids. The thermodynamic driver of "phosphate fixation" is precipitation of highly insoluble AlPO₄·2H₂O, FePO₄·2H₂O, and hydroxyapatite-like Ca₁₀(PO₄)₆(OH)₂ in calcareous soils:

  Al³⁺ + HPO₄²⁻ + 2H₂O → AlPO₄·2H₂O(s) + H⁺

Soluble orthophosphate is typically micromolar in soil solution; plants acquire P through transporter proteins (PHT family) whose kinetics saturate in the 1–100 μM range.

### 3.4 Redox and pe/pH

Soil pe spans roughly +13 (well-aerated) to −4 (strongly reduced paddy/flooded), coupled to pH by pe ≈ 16 − pH at equilibrium for the O₂/H₂O couple boundary. Sequence of reduction as O₂ depletes: NO₃⁻ → Mn(IV) oxides → Fe(III) oxides → SO₄²⁻ → CO₂. Denitrification:

  2NO₃⁻ + 12H⁺ + 10e⁻ → N₂ + 6H₂O

(or NO₂⁻/N₂O intermediates; N₂O is the potent greenhouse byproduct). Dissolved Fe²⁺ and Mn²⁺ accumulate under reducing conditions, producing characteristic grey/blue-green mottled "gley" horizons and, upon oxidation, orange Fe(III) mottles ("pseudogley").

## 4. Physics of the soil matrix

Soil texture (sand 0.05–2 mm, silt 0.002–0.05 mm, clay <0.002 mm) governs water retention (field capacity ~ −33 kPa, wilting point ~ −1500 kPa, matric-potential convention) and gas diffusion. Pore geometry controls both water film thickness — which gates solute diffusion to roots — and O₂ supply, hence redox. Aggregate structure (crumbs, peds) emerges from clay–organic-matter flocculation and wetting/drying; sodium saturation disperses aggregates (Na⁺ > ~15 % exchangeable Na causes dispersion), remedied by gypsum:

  CaSO₄·2H₂O(s) + 2NaX → CaX₂ + Na₂SO₄ + 2H₂O

## 5. Atomic/molecular and structural chemistry

Key solid phases:

- **Clay layer silicates**: 2:1 phyllosilicates (montmorillonite, illite, vermiculite) built from tetrahedral SiO₄ sheets alternating with octahedral Al/Mg sheets; isomorphic substitution (Al³⁺ for Si⁴⁺ in tetrahedral sheet; Mg²⁺ for Al³⁺ in octahedral sheet) generates the layer charge (~0.2–0.6 eq/mol formula unit). Interlayer cations and water produce swelling behavior. Kaolinite (1:1) has little charge and little swelling.
- **Oxides/hydroxides**: goethite α-FeOOH, hematite α-Fe₂O₃, gibbsite Al(OH)₃, ferrihydrite — high specific surface, pH-dependent charge, dominant P sorbents.
- **Carbonates**: calcite CaCO₃, dolomite CaMg(CO₃)₂ — buffer soil pH near 8.3 (calcite) via CO₂ equilibrium.
- **Organic matter**: humic acids (higher MW, flocculate at low pH), fulvic acids (lower MW, mobile), and particulate organic matter; carboxyl and phenolic-OH groups dominate charge and metal complexation.

## 6. Laws and equilibria used routinely

- Henry's law for gas exchange (NH₃ volatilization, N₂O, CO₂).
- Davies or extended-Debye–Hückel for activity corrections in concentrated soil solutions.
- Langmuir/Freundlich isotherms for sorption (though soils show nonlinear, hysteretic behavior — Freundlich exponent n often <1 for pesticides, see D078).
- Saturation indices (SI = log IAP/K_sp) for gypsum, calcite, Fe/Mn/Al phosphates.
- van't Hoff/Clausius–Clapeyron temperature corrections for K_sp and gas solubility.

## 7. Thermodynamics and energetics

Liming reaction energetics:

  CaCO₃(s) + 2H⁺ → Ca²⁺ + CO₂(g) + H₂O      ΔH ≈ −9.1 kJ mol⁻¹ H⁺ (order-of-magnitude; depends on CO₂ partial pressure) (unverified — check thermodynamic tables before publication)

In practice the neutralizing value of lime is quoted as CaCO₃-equivalent: 1 mol CaCO₃ neutralizes 2 mol H⁺. The effectiveness of a liming material depends on particle size (fineness index), purity (CCE), and reactivity — fine particles react fast but are lost to runoff.

Nutrient availability windows: P availability is U-shaped vs pH (fixation by Fe/Al below ~5.5 and Ca above ~7.5); Zn, Fe, Mn are less available above pH ~7 due to carbonate/hydroxide precipitation (e.g., Zn²⁺ + 2HCO₃⁻ → ZnCO₃(s) + CO₂ + H₂O); Mo increases with pH.

**Worked example — phosphate speciation and fixation at fixed pH.** For the phosphoric acid system (pK_a1 ≈ 2.15, pK_a2 ≈ 7.20, pK_a3 ≈ 12.3 at 25 °C, I ≈ 0; in soil solution use Davies-corrected values), at pH 6.0 the dissolved fraction is dominated by H₂PO₄⁻: α(H₂PO₄⁻) ≈ 1/(1 + [H⁺]/K_a2 + K_a3/[H⁺] ...) — more precisely, with pH between pK_a2 and well below pK_a3, [H₂PO₄⁻]/[HPO₄²⁻] = [H⁺]/K_a2 ≈ 10^(7.2−6.0) ≈ 16, so ~94 % of dissolved phosphate is H₂PO₄⁻ and ~6 % HPO₄²⁻ (PO₄³⁻ is negligible below pH 9). The agronomic consequence: plants take up both species via different transporter families (PHT1;1 prefers H₂PO₄⁻-like uptake in many species), and the dominant surface-reaction partner changes with pH — proton-promoted dissolution of Al/Fe phosphates matters below pH ~6.5, while Ca-phosphate precipitation dominates above ~7. A solubility check for strengite FePO₄·2H₂O: K_sp ≈ [Fe³⁺][H₂PO₄⁻]-equivalent... K_sp(strengite) is expressed as pK_sp ≈ 26 (log K for FePO₄·2H₂O ⇌ Fe³⁺ + H₂PO₄⁻ + 2H₂O is about −26; unverified — check Lindsay's tables) — in practice the controlling constraint is that Fe³⁺ activity at pH 5–6 is itself buffered by goethite/ferrihydrite solubility, so phosphate solubility is set by coupled equilibria, not a single K_sp. This is why soil-test P extractants (Olsen/Bray) are empirical correlates rather than thermodynamic measures.

**Worked example — carbonic acid system under elevated soil pCO₂.** Henry's law: [CO₂(aq)] = K_H·pCO₂ with K_H ≈ 0.034 mol L⁻¹ atm⁻¹ at 25 °C. At soil pCO₂ = 10⁻².5 atm (~3×10⁻³, typical rhizosphere), [CO₂(aq)] ≈ 1.1×10⁻⁴ M. With pK_a1' (apparent, including CO₂(aq)+H₂CO₃) ≈ 6.35: at pH 6.0, [HCO₃⁻] = [CO₂*]·10^(pH−pK_a1) = 1.1×10⁻⁴ × 10^(−0.35) ≈ 4.9×10⁻⁵ M; at pH 7.0 it rises to ~4.9×10⁻⁴ M. Doubling soil pCO₂ (root respiration, flooding) roughly doubles dissolved inorganic carbon at fixed pH and lowers pH ~0.3 units at fixed alkalinity — the mechanism behind acidification of poorly drained soils and of CO₂ enrichment experiments.

## 8. Nutrient cycles

### 8.1 Carbon

Soil organic carbon (SOC) pools range from labile (weeks) to passive (millennial). Inputs: root exudates (sugars, amino acids, organic acids), litter, charcoal (pyrogenic carbon). Outputs: heterotrophic respiration (CO₂), leaching of dissolved organic carbon, and erosion. The Rh factor (rhizosphere priming) can accelerate SOC mineralization near roots. Conservation tillage and cover crops retain SOC; the global significance is the soil–climate feedback, now a major research front.

### 8.2 Nitrogen

Soil N exists as organic N (~95–98 % of total), exchangeable NH₄⁺, and NO₃⁻/NO₂⁻. Key processes:

- **Nitrogen fixation**: biological N₂ → NH₃ (nitrogenase: N₂ + 8H⁺ + 8e⁻ + 16ATP → 2NH₃ + H₂ + 16ADP + 16Pᵢ); symbiotic (Rhizobium–legume), free-living (Azotobacter, cyanobacteria), and asymbiotic. Energy cost ~16–30 ATP per N₂; legume nodules supply leghemoglobin to protect nitrogenase from O₂.
- **Mineralization/ammonification**: organic-N → NH₄⁺ (heterotrophic microbes).
- **Nitrification** (two-step, obligately autotrophic):
  - NH₄⁺ + 1.5O₂ → NO₂⁻ + 2H⁺ + H₂O (Nitrosomonas; ammonia monooxygenase)
  - NO₂⁻ + 0.5O₂ → NO₃⁻ (Nitrobacter/Nitrospira; nitrite oxidoreductase)
  Combined: NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O. Acidifies soil; NO₂⁻ accumulation is toxic and unstable.
- **Denitrification**: under O₂ depletion, NO₃⁻/NO₂⁻ reduced to N₂, N₂O, NO. N₂O global-warming potential ≈ 265–273× CO₂ over 100 yr (IPCC AR6-era value; verify current assessment). Nitrification inhibitors (e.g., dicyandiamide, nitrapyrin) and nitrification inhibition by ammonium (AMO substrate competition) modulate emissions.
- **Volatilization**: NH₃ loss rises with pH >7, high temperature, surface-applied urea without incorporation. Equilibrium NH₄⁺ ⇌ NH₃(aq) + H⁺ (pK_a ≈ 9.25 at 25 °C).
- **Leaching/runoff**: NO₃⁻ mobile; in humid regions nitrate leaching is the dominant N loss pathway.

### 8.3 Phosphorus

Total P in soil is dominated by organic P and mineral P; plant-available P is the small soluble orthophosphate pool plus slowly desorbing sorbed P. P has no significant atmospheric gas phase; losses are erosion (particulate), leaching (small as ortho-P; significant in some soils as colloidal or dissolved organic P), and runoff. The "P paradox" — abundant total P but low availability — makes P-use efficiency the central agronomic issue. Mycorrhizal hyphae extend the P-depletion zone and secrete phosphatases to hydrolyze organic P esters (phytate being the dominant organic P form).

### 8.4 Sulfur

Sulfur cycles through sulfate (SO₄²⁻, the main plant form), organic S (ester sulfates, sulfonates), sulfide minerals, and gaseous H₂S/DMS/CS₂. Atmospheric deposition (SO₂/H₂SO₄, sea-spray sulfate, volcanic) historically supplied most plant S; industrial desulfurization reduced deposition in Europe/North America, creating S deficiencies where fertilizer S isn't applied. Sulfate reduction in waterlogged soils produces H₂S, which is toxic and responsible for "sour" soils; oxidation:

  H₂S + 2O₂ → H₂SO₄ (overall; intermediates via S⁰)

### 8.5 Secondary nutrients and micronutrients

K is held by exchange sites and in illite interlayers (fixation of non-exchangeable K). Ca/Mg behave as exchangeable bases controlling pH and structure. Micronutrients Fe, Mn, Zn, Cu, B, Mo, Cl, Ni behave as cationic or anionic trace species governed by pH and redox; MoO₄²⁻ availability rises with pH while cationic micronutrients fall.

## 9. Structure–property and reactivity relationships

- Clay surface charge density controls CEC and K fixation.
- Organic matter aromaticity/carboxyl density controls metal complexation strength; humic substances bind Cu²⁺, Pb²⁺, Cd²⁺ strongly (log K values span orders of magnitude across metals — cite WHAM/CHESS models rather than tabulated averages).
- Redox couples (Fe³⁺/Fe²⁺ E°' ≈ +0.77 V at standard state; in soil the pe-pH line fixes ~pe = 13 − pH region) determine speciation of redox-active nutrients.
- Salinity: exchangeable Na percentage >~15 (SAR >~13) causes dispersion; osmotic potential reduces water availability before toxicity proper.
- Humic-metal binding follows Irving–Williams-type selectivity for first-row transition metals but is modulated by pH-dependent carboxol acidity: Cu²⁺ and Pb²⁺ bind more strongly than Ca²⁺/Mg²⁺ at all pH, while Al³⁺/Fe³⁺ compete via hydrolysis products (Al(OH)²⁺, Fe(OH)²⁺ dominate at circumneutral pH, not the bare ions).

**Worked example — pe/pH speciation of iron.** For the Fe³⁺/Fe²⁺ couple E° = +0.771 V (for Fe³⁺ + e⁻ → Fe²⁺). In soil the relevant boundary is Fe(OH)₃(am)/Fe²⁺: combining Fe(OH)₃(s) + 3H⁺ ⇌ Fe³⁺ + 3H₂O (log K ≈ 3.5–4 for amorphous ferrihydrite — order-of-magnitude, check Lindsay) with the Fe³⁺/Fe²⁺ couple gives the well-known pe–pH line pe ≈ 13.0 − pH for the Fe(OH)₃/Fe²⁺ boundary (approximately; the exact intercept depends on Fe²⁺ activity and which Fe(III) solid controls). At pH 6.5 the boundary sits at pe ≈ 6.5 — well-oxygenated surface soils (pe +10 to +13) keep Fe as insoluble Fe(III) oxides; flooded rice paddies drop to pe ~0–4 and Fe²⁺ reaches millimolar concentrations in solution. Toxicity check: Fe²⁺ concentrations above ~1–2 mM are phytotoxic to many crops ("Fe toxicity" in acid sulfate soils and flooded lowlands), and upon drainage the Fe²⁺ oxidizes and hydrolyzes:

  4Fe²⁺ + O₂ + 10H₂O → 4Fe(OH)₃(s) + 8H⁺

releasing ~2 mol H⁺ per mol Fe oxidized — the mechanism of acidification when reduced soils are aerated ("acid sulfate soil" formation after drainage of mangroves or sulfidic sediments).

**Worked example — potassium fixation and non-exchangeable K.** Illite interlayer K is released by weathering/hydrolysis at edge sites; in K-depleted soils plants can access non-exchangeable K via root-induced acidification and ligand-promoted dissolution. Fixation of applied K occurs when K⁺ enters vermiculite/mica interlayers and becomes non-exchangeable — measured by the difference between "exchangeable K" (NH₄-acetate extractable) and "total K" minus structural K; agronomically, soils with low exchangeable K but high total K have a K-buffering capacity that resists deficiency but resists fertilization response too. Ammonium-based fertilizers (NH₄NO₃, diammonium phosphate) can *displace* exchangeable K because NH₄⁺ and K⁺ compete for the same sites — the basis of the "K luxury consumption" and fertilizer-antagonism literature.

**Worked example — gypsum requirement vs. lime requirement.** For a sodic soil (exchangeable Na⁺ = 5 cmol_c kg⁻¹, CEC = 15), reclaiming Na to acceptable levels (~1 cmol_c kg⁻¹ exchangeable Na, ~7 % ESP) requires replacing ~4 cmol_c kg⁻¹ of Na with Ca: gypsum CaSO₄·2H₂O (MW 172.2) supplies 2 mol charge per mol → 4 cmol_c kg⁻¹ ÷ 2 = 2 cmol gypsum per kg soil... per hectare to 20 cm (~2.4×10⁶ kg soil): 4 cmol_c kg⁻¹ × 2.4×10⁶ kg = 9.6×10⁶ cmol_c = 96 kmol charge → 48 kmol CaSO₄·2H₂O × 172 g/mol ≈ 8.3 t ha⁻¹. This is the classic "tons of gypsum per hectare" scale — mechanically simple, hydraulically demanding because the displaced Na₂SO₄ must be leached below the root zone, requiring ~15–30 cm of effective rainfall or irrigation over weeks.

## 10. Experimental and analytical methods

- **pH**: 1:1 soil:water or 1:2.5 suspensions; paste pH preferred for field-relevant value; buffer-index methods estimate reserve acidity.
- **CEC**: ammonium-acetate or BaCl₂-TEA displacement; effective vs. potential CEC depends on pH.
- **N forms**: KCl extraction for NH₄⁺/NO₃⁻ (colorimetric indophenol/nitrate reduction); Kjeldahl or Dumas combustion for total N; ¹⁵N isotope dilution for mineralization rates.
- **P forms**: Olsen (NaHCO₃, for calcareous), Bray-1 (acid fluoride, acid soils), Mehlich-3 extractants; sequential fractionation (Hedley–Stewart–Tiessen) for labile/Fe-bound/Ca-bound/organic P.
- **S**: sulfate by turbidimetry or IC; total S by combustion.
- **Micronutrients**: DTPA/EDTA chelate extracts for plant-available fraction; ICP-OES/MS detection.
- **Redox**: Pt electrodes with calomel reference (Eh), or colorimetric indicators (e.g., α,α'-dipyridyl for Fe²⁺).
- **Stable isotope probing / nanoSIMS**: links phylogeny to element fluxes.

## 11. Quantitative chemistry and models

- **Nutrient recommendation equations**: fertilizer rate = yield target × removal coefficient + soil-test calibration + efficiency factor. Removal coefficients (kg nutrient per tonne grain) are empirically tabulated per crop (e.g., maize grain ~2.5 kg P₂O₅, ~12 kg K₂O per tonne — verify against current agronomy tables).
- **Buffer pH equations**: ΔpH predicted from lime requirement via titratable acidity; the Shoemaker–McLean–Pratt buffer is the standard field method.
- **Leaching models**: convective-dispersive transport with first-order decay (nitrate is conservative; pesticides sorb, see D078).
- **Geochemical speciation codes**: PHREEQC, MINTEQ, WHAM for equilibrium; reactive-transport via HP1/HP2 (coupling PHREEQC to flow codes) and CLM/ORCHIDEE for field-scale N cycling.
- **Greenhouse accounting**: N₂O and CO₂ fluxes modeled per IPCC tier methods.
- **Nutrient-budget closure**: farm-gate balances (inputs as fertilizer/manure/mineralization vs. outputs in harvest, leaching, volatilization, denitrification) typically show 50–90 % of applied N unaccounted in harvest — the "missing N" is largely gaseous (N₂, N₂O) and dissolved-organic losses, an active measurement problem.

### Worked quantitative examples

**(a) Fertilizer recommendation from yield and removal.** Corn grain removes approximately 12 kg N, 2.5 kg P₂O₅-equivalent P (~1.1 kg P), and 12 kg K₂O-equivalent K per tonne of grain harvested (removal coefficients vary by cultivar and are tabulated in regional extension guides; treat values as illustrative). For a yield target of 10 t ha⁻¹ with soil-test levels supplying an estimated 60 % of N demand (typical for medium-fertility soils — verify with local calibration):

  N needed from fertilizer ≈ 10 t × 12 kg/t × (1 − 0.6) ≈ 48 kg N ha⁻¹

converted to product mass via N content: urea CO(NH₂)₂ is 46.7 % N → ~103 kg urea ha⁻¹; ammonium nitrate NH₄NO₃ is 35 % N → ~137 kg ha⁻¹. P₂O₅-equivalent is the agronomic convention (P₂O₅ MW 142, contains 43.6 % P); single superphosphate ~16–20 % P₂O₅, triple superphosphate ~44–48 % P₂O₅. The soil-test calibration factor (kg fertilizer per unit soil-test index) is the least mechanistic and most empirical part of the recommendation — it folds in fixation, mineralization, and use efficiency into a single coefficient.

**(b2) Sulfur oxidation and the acid-generating budget of reduced soils.** When waterlogged or pyritic soils are drained and aerated, chemolithotrophic sulfur oxidation generates acidity that can exceed anything liming can economically fix. The overall pyrite oxidation (mediated by Thiobacillus and abiotic Fe³⁺ catalysis) is:

  4FeS₂ + 15O₂ + 14H₂O → 4Fe(OH)₃(s) + 8H₂SO₄

Check balance: Fe 4=4; S 8=8; O left 30+14 = 44, right 12+32 = 44 ✓; H 28=28 ✓. Net proton yield: 8 mol H₂SO₄ per 4 mol pyrite = 2 mol H₂SO₄ (4 mol H⁺) per mol FeS₂. With M(FeS₂) ≈ 120 g/mol, one tonne of pyrite can generate 1000/120 ≈ 8.3 kmol FeS₂ → 33.3 kmol H⁺ → neutralization requires 16.7 kmol CaCO₃ ≈ 1.67 t CaCO₃ per tonne pyrite — before counting the acidity stored in exchangeable Al³⁺ and Fe²⁺ already produced while reduced. This is the quantitative basis for "acid sulfate soil" management: either keep reduced soils permanently flooded (maintain the reducing condition that precipitates sulfide rather than sulfate) or plan multi-year, multi-tonne liming programs. Elemental sulfur applied as a fertilizer oxidizes more gently but still acidifies: S⁰ + 1.5O₂ + H₂O → H₂SO₄ (2 mol H⁺ per mol S; ~3.1 kg CaCO₃ neutralization per kg S if fully oxidized — the basis of sulfur-amendment liming in high-pH soils where acidification, not alkalinity, is the goal).

**(c2) Nitrate leaching: transport without retardation.** Nitrate is the archetypal non-sorbing solute: K_d ≈ 0 (anion-excluded from negatively charged clay surfaces, no organic partitioning), so the retardation factor R = 1 + (ρ_b/θ)K_d ≈ 1 — nitrate moves essentially with the soil water. Pore-water velocity v_w ≈ recharge/θ. For a humid temperate soil with annual recharge 400 mm and volumetric water content θ ≈ 0.3: v_w ≈ 1.33 m yr⁻¹ downward through the root zone; nitrate applied after harvest or in excess of crop uptake thus reaches 1 m depth within roughly a year absent plant uptake, and tile drains or the water table within a few years — matching observed nitrate breakthrough times in lysimeter studies. Two processes modify the ideal picture: (i) denitrification in microsites removes nitrate where carbon and anoxia coexist, and (ii) plant uptake creates a sink whose strength depends on rooting depth and season. The leaching-loss fraction is what closes the farm-gate N balance's "missing N" — typically 10–50 % of surplus N in humid regions, vs. volatilization dominating in arid calcareous systems.

**(b) Denitrification electron balance.** The reduction NO₃⁻ → N₂ is an 8-electron-per-N process in proton form: NO₃⁻ + 10H⁺ + 8e⁻ → ½N₂ + 5H₂O (i.e., 5 e⁻ per N atom; the 2NO₃⁻ form with 10 e⁻ is the same stoichiometry for 2 N). Organic matter as CH₂O (formaldehyde-equivalent) donates 4 e⁻ per carbon: CH₂O + H₂O → CO₂ + 4H⁺ + 4e⁻. Combining, denitrification of nitrate by organic carbon:

  5CH₂O + 4NO₃⁻ + 4H⁺ → 4NO₂⁻ ... (intermediate) — net: 5CH₂O + 4NO₃⁻ + 4H⁺ → 2N₂ + 5CO₂ + 7H₂O

Check: 4 N reduced (4×5 = 20 e⁻); 5 C oxidized (5×4 = 20 e⁻). Balanced. So ~1.25 mol C per mol NO₃⁻-N denitrified; in mass terms ~15 g CH₂O-equivalent per g NO₃⁻-N. This is why carbon-poor soils denitrify slowly — electron-donor limitation, not nitrate limitation, often controls the rate.

**(c) Ammonia volatilization equilibrium.** For surface-applied urea, hydrolysis (urease: CO(NH₂)₂ + H₂O → 2NH₃ + CO₂) followed by NH₃(aq) ⇌ NH₃(g) partitioning sets the loss. With pK_a(NH₄⁺) = 9.25 at 25 °C: fraction as NH₃(aq) = 1/(1+10^(pK_a−pH)). At pH 7.0 only ~0.56 % is NH₃(aq), but the gas-phase partitioning (Henry constant ~57 M atm⁻¹) plus wind removal makes even this fraction consequential over days at pH >7.5 — the basis for the recommendation to incorporate urea or use urease/nitrification inhibitors (e.g., N-(n-butyl)thiophosphoric triamide, NBPT, which hydrolyzes to the active phosphorodiamidate inhibitor within days).

**(d) Worked volatilization-loss estimate.** On a calcareous soil at pH 8.3, the aqueous NH₃ fraction = 1/(1+10^(9.25−8.3)) = 1/(1+8.9) ≈ 10 %. Urea hydrolysis is rapid (days; urease is abundant in topsoil), producing ~2 mol NH₄⁺/NH₃ per mol urea — 46.7 g N per 60 g urea. A surface application of 100 kg urea ha⁻¹ contains 46.7 kg N ≈ 3.34 kmol N; if 10 % of the hydrolyzed N partitions as NH₃ and a fraction f of that escapes to the atmosphere over the ~7-day vulnerable window (f depends on temperature, wind, moisture — typically 30–70 % of the NH₃(aq) pool on a warm dry day, much less if rain incorporates it), total N loss ≈ 3.34 kmol × 0.10 × 0.5 ≈ 0.17 kmol N ≈ 2.3 kg N ha⁻¹ — order 5 % of applied N, consistent with field-measured volatilization losses of 5–30 % for surface urea on high-pH soils. The lever is visible in the formula: loss ∝ NH₃(aq) fraction ∝ 10^(pH−pK_a), so incorporation (which bypasses the gas phase entirely by placing NH₄⁺ in the soil), irrigation, or acidifying amendments attack different terms of the same equation.

**(e) Worked example — effective vs. potential CEC on an acid soil.** A strongly acid Oxisol tests at pH 4.5 with exchangeable bases summing to 2.0 cmol_c kg⁻¹ and BaCl₂-TEA CEC of 12 cmol_c kg⁻¹. Ammonium-acetate extraction at the soil's own pH would recover less than the full 12 because variable-charge edge sites and humic groups are protonated and non-exchangeable at pH 4.5; the effective CEC may be only ~6–8 cmol_c kg⁻¹ (method- and soil-dependent). Consequence: a liming program must target the *potential* CEC (sites that will exist at the target pH), not the effective value — the SMP buffer method estimates the titratable acidity directly, sidestepping the circularity. This is why "CEC" without a method qualifier is meaningless for variable-charge soils, and why soil-test reports from different laboratories can disagree by 50 % on such soils.

**(f) Worked example — carbonate precipitation of micronutrients.** Zn²⁺ availability collapses near neutral pH because of coupled carbonate equilibria. Zinc carbonate K_sp ≈ 10⁻¹⁰·⁰ (order-of-magnitude; ZnCO₃(s) ⇌ Zn²⁺ + CO₃²⁻). In a soil solution at pH 7 with inorganic carbon dominated by HCO₃⁻ (say 1 mM) and pCO₂ ≈ 10⁻² atm (typical soil air), [CO₃²⁻] is set by pK_a2 = 10.33: [CO₃²⁻] = [HCO₃⁻]·10^(pH−pK_a2) ≈ 10⁻³ × 10^(7−10.33) ≈ 4.7×10⁻⁷ M. Then [Zn²⁺] at saturation = K_sp/[CO₃²⁻] ≈ 10⁻¹⁰/4.7×10⁻⁷ ≈ 2×10⁻⁴ M ≈ 13 mg Zn/L — orders of magnitude above plant-adequate solution Zn (~10⁻⁸–10⁻⁶ M), so bulk carbonate precipitation is not the direct cause of Zn deficiency; the real mechanism is adsorption/precipitation on oxide surfaces and competition with Ca/Mg at exchange sites plus organic complexation reducing free-ion activity. At pH 8.5, [CO₃²⁻] ≈ 1.5×10⁻⁵ M and free Zn²⁺ drops to ~10⁻⁵ M — still high in absolute terms, but activity coefficients, Zn–HCO₃ complexes, and surface sorption compound the decline. The lesson is the general one: for trace metals, *activity of the free aquo ion* — not total dissolved metal — sets bioavailability, which is why DTPA extracts and plant-tissue tests, not solution chemistry alone, drive micronutrient recommendations. Iron follows the same logic through Fe(OH)₃ solubility and chelation by phytosiderophores (gramineous crops) or nicotianamine-type ligands (all plants).

**(g) Worked example — irrigation-induced salinity and sulfate accumulation.** In arid irrigation, evapotranspiration removes ~95–99 % of applied water but ~0 % of dissolved salts: salt mass is conserved while water volume shrinks. Irrigation water at ECw = 1 dS m⁻¹ (~640 mg/L TDS) applied at 800 mm/yr adds ~5.1 t ha⁻¹ yr⁻¹ of salt; with 90 % evapotranspirative loss and 10 % leaching fraction, steady-state soil salinity is set by the salt balance — the classic Rhoades leaching-requirement estimate LR ≈ ECw/(5·ECe − ECw) for a target root-zone ECe of ~4 dS m⁻¹ gives LR ≈ 1/(20−1) ≈ 0.05, i.e., ~5 % of applied water must drain below the root zone to hold salinity at threshold — the quantitative basis of the FAO-56 leaching-requirement tables. Where drainage is inadequate, salts concentrate: gypsum (CaSO₄·2H₂O) precipitates at ~EC ≈ 2–4 dS m⁻¹, halite at higher salinity, and Na carbonates/bicarbonates (NaHCO₃, Na₂CO₃) dominate the residual solution — the chemistry behind "black alkali" soils where high pH (>8.5) disperses organic matter into dark surface crusts.

**(h) Worked example — exchangeable-K vs. structural K in a weathered soil.** Total K in a humid-zone mineral soil is ~90 % structurally bound in micas/feldspars, ~5–10 % in secondary clay interlayers (exchangeable + non-exchangeable interlayer), and <2 % exchangeable. The plant-available pool is replenished from interlayer K by three routes: (i) equilibrium exchange with solution K⁺ (fast, but the exchangeable pool itself is small — often <0.3 cmol_c kg⁻¹); (ii) diffusion from interlayer positions (slow, months–years); (iii) proton- and ligand-promoted weathering of mica edges (very slow, decades). Crop removal of ~20–50 kg K₂O ha⁻¹ (≈17–42 kg K) against an exchangeable pool of ~500 kg K ha⁻¹ in the topsoil means the exchangeable pool turns over several times per season — the buffer is the interlayer release rate, which is why K-deficiency symptoms (marginal chlorosis on older leaves) appear first on high-Ca soils and after liming (Ca²⁺ competes for exchange sites) even when soil-test K looks adequate by ammonium-acetate extraction. This is the chemical explanation for the poor correlation between routine soil-test K and crop response on certain soil orders — the extract measures the exchangeable pool, but availability is governed by release kinetics.

**(i) Worked example — from mineral CEC to field CEC.** Pure montmorillonite carries ~80–120 cmol_c kg⁻¹ of permanent charge (two octahedral Mg-for-Al substitutions per formula unit, ~0.3–0.6 eq per O₁₀(OH)₂ unit). A soil containing 30 % clay is therefore *not* 30 % × 100 = 30 cmol_c kg⁻¹: CEC is diluted by the sand and silt fractions and dominated by whichever clay is present. A kaolinitic soil with 30 % kaolinite (CEC ~5–15 cmol_c kg⁻¹) and 2 % humic matter (CEC ~150–300 cmol_c kg⁻¹) totals roughly 30%×10 + 2%×200 ≈ 3 + 4 ≈ 7–9 cmol_c kg⁻¹ — organic matter supplies ~half the CEC at just 2 % abundance, which is why CEC tracks organic matter better than clay on many soils and why practices that build SOC (cover crops, reduced tillage) measurably raise nutrient retention. Conversely, subsoils with the same clay but no organic matter have CECs of only ~3–5 cmol_c kg⁻¹ — an order of magnitude below topsoil — which is why deep rooting crops mine a different chemical environment than shallow-rooted ones and why subsoil acidity/Al³⁺ toxicity is a distinct management problem (liming must be incorporated or the roots must acidify-tolerate their way down).

**(j) Worked example — rhizosphere pH and nutrient solubilization.** Roots acidify the rhizosphere by ~0.5–2 pH units through proton release (to balance cation uptake — "cation–anion balance"), organic-acid exudation (citrate, malate, oxalate), and root respiration CO₂. The consequence for P: citrate and malate chelate Fe³⁺/Al³⁺, dissolving Fe/Al phosphates that are insoluble at bulk-soil pH; for Fe: the same exudates reduce Fe(III) oxides or chelate Fe³⁺ directly; for K: acid attack on mica edges accelerates interlayer release. This rhizosphere engineering is why "available P" in a soil test (bulk extractant) systematically underestimates what a living root accesses — the rhizosphere is a chemically distinct microenvironment, and breeding for exudate profiles is an active research front. The proton balance is also why ammonium fertilizers acidify rhizospheres (NH₄⁺ uptake releases H⁺) while nitrate fertilizers alkalinize them (NO₃⁻ uptake consumes H⁺ or releases OH⁻) — a mechanistic explanation for the liming effect of nitrate-based vs. ammonium-based fertility observed in field trials.

**(k) Worked example — exchangeable sodium percentage and the dispersion threshold.** ESP = exchangeable Na⁺/CEC × 100 %. For a soil with CEC = 15 cmol_c kg⁻¹, the classic dispersion threshold (ESP ≈ 15 %) corresponds to exchangeable NaX = 0.15 × 15 = 2.25 cmol_c kg⁻¹. Below that, flocculation is maintained by divalent Ca²⁺ bridging between clay platelets (the DLVO picture: Ca²⁺ compresses the double layer and provides specific bridging sites at clay edges); above it, monovalent Na⁺ leaves a thick, hydrated diffuse layer and platelets repel — aggregates disperse, hydraulic conductivity collapses by orders of magnitude, and the surface seals under rainfall. The corresponding solution-side index is SAR: the empirical calibration ESP ≈ 1.475·ESR/(1 + 0.0147·ESR)^0.5 (USDA Salinity Laboratory form, where ESR = NaX/(CaX+MgX+KX+NaX) as an equivalent fraction) links exchangeable composition to irrigation-water SAR. Check consistency for ESP = 15 %: ESR = 0.15 → SAR ≈ 1.475×0.15/(1+0.0147×0.15)^0.5 ≈ 0.221/1.0011 ≈ 0.22 — the formula's exact form varies across USDA editions, so verify against the current Salinity Laboratory handbook before quantitative use; the operational point is the widely cited rule that SAR ≈ 13 corresponds to ESP ≈ 15, the boundary used in FAO-29 irrigation-water guidelines. The management arithmetic is then simple: to reclaim a soil at ESP = 20 % down to ESP = 10 % on CEC = 15 requires replacing 1.5 cmol_c kg⁻¹ of NaX with Ca²⁺ — the gypsum-requirement calculation of §9 already worked (≈8.3 t ha⁻¹ for a 20 cm layer) — after which the *rate-limiting step is leaching*, not chemistry: displaced Na₂SO₄ must be carried below the root zone by ~15–30 cm of effective water, which is why reclamation is measured in months of irrigation, not days.

**(l) Worked example — Al³⁺ hydrolysis speciation and the 1-pH-unit leverage.** In acid soils the phytotoxic species is free or mononuclear-hydrolyzed Al: Al³⁺ ⇌ AlOH²⁺ + H⁺ (pK_a1 ≈ 5.0), AlOH²⁺ ⇌ Al(OH)₂⁺ + H⁺ (pK_a2 ≈ 5.9), Al(OH)₂⁺ ⇌ Al(OH)₃⁰ + H⁺ (pK_a3 ≈ 6.5) — values for zero ionic strength; the exact ladder depends on the solid phase controlling Al (gibbsite vs. amorphous Al(OH)₃) and must be verified in speciation codes (PHREEQC/MINTEQ) before design use. For total soluble mononuclear Al = 100 μM, the fraction present as Al³⁺ is α₀ ≈ 1/(1 + 10^(pH−pK_a1) + 10^(2pH−pK_a1−pK_a2) + ...). At pH 4.5: terms are 10^(−0.5) ≈ 0.32, 10^(−1.9) ≈ 0.013, higher terms negligible → α(Al³⁺) ≈ 1/1.33 ≈ 0.75 → ~75 μM free Al³⁺ — deeply phytotoxic (root-inhibition thresholds are ~10–50 μM free Al³⁺ for sensitive crops, order-of-magnitude). At pH 5.5: first term 10^(0.5) = 3.2, second 10^(−0.2) ≈ 0.63, third ~10^(−0.5) ≈ 0.3 → denominator ≈ 5.1 → α ≈ 0.20 → ~20 μM Al³⁺ plus substantial AlOH²⁺/Al(OH)₂⁺ (which are also toxic, somewhat less so). At pH 6.0 the dominant species shifts to Al(OH)₂⁺/Al(OH)₃⁰ and free Al³⁺ falls below ~1 μM. The leverage is exponential: raising pH from 4.5 to 5.5 cuts free Al³⁺ by ~40× — this is why a modest liming investment (moving soil pH one unit) converts an Al-toxic soil into an Al-safe one, and why Al-tolerant cultivars (e.g., in maize and sorghum) are essentially breeding for root organic-acid exudation that locally lowers rhizosphere Al³⁺ activity rather than for Al uptake.

**(m) Worked example — elemental-sulfur acidification arithmetic.** Elemental S is applied as an acidifying amendment on high-pH soils (sodic/saline reclamation, S-oxidation to sulfate). The net reaction S⁰ + 1.5O₂ + H₂O → H₂SO₄ yields 2 mol H⁺ per mol S (as H₂SO₄ → 2H⁺ + SO₄²⁻). Per kg of S (M = 32.06 g/mol): 1000/32.06 ≈ 31.2 mol S → 62.4 mol H⁺ → neutralization demand 31.2 mol CaCO₃-equivalent ≈ 3.12 kg CaCO₃ per kg S. Field doses of 100–500 kg S ha⁻¹ thus generate ~0.3–1.6 t ha⁻¹ of acidity — comparable to the lime requirement of moderately acid mineral soils, but delivered slowly (oxidation by *Thiobacillus thiooxidans* is temperature- and moisture-limited, taking weeks–months, which is why S is used where *gradual* acidification is wanted and lime where immediate neutralization is needed). The sulfur also ends as sulfate — a plant nutrient — so S-amendment is agronomically double-counted: it supplies S while acidifying. On calcareous sodic soils (pH >8, ESP high) the acidity dissolves native CaCO₃ to release Ca²⁺ for exchange — a slower, cheaper reclamation than gypsum in some settings, provided the soil is not so calcareous that the acid is consumed before reaching exchange sites.

**(n) Worked example — phosphate sorption capacity and the P-fixation budget.** Soil P retention can be estimated with a Langmuir-type isotherm on the dominant sorbent (Fe/Al oxides, clay edges): q = q_max·K_L·C/(1 + K_L·C). For a ferrihydrite/goethite-dominated topsoil, literature q_max values for phosphate span roughly 10³–10⁴ mg P kg⁻¹ and K_L ~0.1–1 L mg⁻¹ (order-of-magnitude; strongly soil-specific — cite sorption studies for the soil order before use). Take q_max = 2000 mg kg⁻¹, K_L = 0.5 L mg⁻¹, and soil-solution P = 10 μM orthophosphate (as HPO₄²⁻-equivalent MW ≈ 95 → ~0.95 mg P L⁻¹; use ~1 mg L⁻¹): q = 2000×0.5×1.0/(1+0.5) ≈ 667 mg P kg⁻¹. Over a hectare of topsoil (2.4×10⁶ kg, 20 cm): sorption capacity ≈ 667 × 2.4×10⁶ mg ≈ 1600 kg P ≈ 3700 kg P₂O₅-equivalent — but this is the *equilibrium* capacity at one solution concentration; the effective fixation pool relevant to fertilizer recovery is smaller because desorption is slow and hysteretic. The practical arithmetic: a crop removing ~20 kg P ha⁻¹ against a soil solution of ~1 mg P L⁻¹ and a sorbed-P buffer of ~500–1000 kg P ha⁻¹ means the soil holds decades of fertilizer P — consistent with Broadbalk legacy-P observations (§12) — while first-year fertilizer-P recovery is typically 10–30 % precisely because most applied P enters the large, slowly exchanging sorbed pool. This is why P recommendations are built on soil-test extractant calibrations, not on solution-phase mass balances.

**(o) Worked example — base-cation saturation ratios and K status.** Given exchangeable Ca²⁺ = 8.0, Mg²⁺ = 2.0, K⁺ = 0.4, Na⁺ = 0.4 cmol_c kg⁻¹ (the §3.2 soil, CEC = 15): K saturation = 0.4/15 ≈ 2.7 %; the base-cation shares = 8.0 : 2.0 : 0.4 ≈ 78 : 19 : 3 %. Extension guidelines (e.g., US Midwestern and European exchangeable-cation-ratio frameworks) commonly target K saturation of roughly 2–5 % of CEC and Mg ≥ ~10 % — the K value of 2.7 % is marginal-to-adequate, consistent with its low absolute content (0.4 cmol_c kg⁻¹ ≈ 156 mg K kg⁻¹ soil). The ratios matter because plants and soils respond to proportions, not just totals: excessive K share relative to Ca/Mg can induce Mg deficiency ("K–Mg antagonism"), while very low K share relative to Ca produces the marginal-chlorosis symptom pattern on older leaves. Two cautions are methodological: (i) exchangeable-cation ratios are only as good as the extractant — ammonium-acetate CEC underestimates variable-charge soils (see §11(e)); (ii) the agronomic "optimal ratio" concept is weaker than the absolute-sufficiency concept — most modern recommendations use soil-test K against crop-specific critical levels rather than enforcing fixed Ca:Mg:K proportions, because ratio prescriptions have repeatedly failed to improve yield when absolute levels are adequate.

**(p) Worked example — N mineralization budget for fertilizer planning.** Gross N mineralization can be estimated from the organic-N pool and a first-order rate: mineralized N = k_min × N_org, where k_min ≈ 1–3 % yr⁻¹ for temperate mineral soils under tillage (order-of-magnitude; varies with C:N of inputs, moisture, temperature — Q₁₀ ≈ 2). For a soil with 0.20 % total N in the top 20 cm (soil mass 2.4×10⁶ kg ha⁻¹): N pool = 0.002 × 2.4×10⁶ = 4800 kg N ha⁻¹; at k_min = 1.5 %: gross mineralization ≈ 72 kg N ha⁻¹ yr⁻¹. Subtract immobilization into microbial biomass (order 20–50 % of mineralized N in C-rich systems, lower where residues are incorporated and balanced with N), gaseous losses during the growing season (~5–15 %), and leaching below the root zone (~10–30 % in humid climates): net plant-available N ≈ 72 × (1 − 0.3) × (1 − 0.15) ≈ 43 kg N ha⁻¹ — the same order as the ~48 kg N ha⁻¹ fertilizer requirement computed in §11(a) for a 10 t ha⁻¹ maize crop on a medium-fertility soil. This closure of the loop — removal coefficient, soil-test calibration, and mineralization budget all pointing to ~40–50 kg N ha⁻¹ — is the consistency check that makes fertilizer recommendations defensible, and it also shows why N use efficiency rarely exceeds ~50 %: the losses are in the budget, not in the recommendation.

**(q) Worked example — humic-metal complexation and free-ion activity.** Soil organic matter binds trace metals through carboxyl and phenolic groups; conditional stability constants for Cu²⁺–humate are log K ~5–7 at pH 5–7 (order-of-magnitude; WHAM/CHESS models give the defensible values). The bioavailability-relevant quantity is the *free* aquo ion. For a soil solution at pH 6.0 with dissolved organic carbon ~50 mg C L⁻¹ (≈ 4×10⁻³ mol L⁻¹ of "active" binding sites of order ~10⁻⁴–10⁻³ M effective — flag: site density is the uncertain parameter), suppose total dissolved Cu = 10 μM and conditional log K' = 6 for Cu–DOC binding: fraction free α ≈ 1/(1 + K'·[L]) where [L] is free ligand ≈ 10⁻⁴ M → α ≈ 1/(1 + 10⁶×10⁻⁴) = 1/101 ≈ 1 % → free Cu²⁺ ≈ 0.1 μM. The same total-Cu soil at pH 4.5 (weaker complexation, log K' ~4–5 and protonated sites) gives α ≈ 0.1–0.5 → free Cu²⁺ ~1–5 μM — a ~10–50× difference in phytoavailable Cu purely from pH-driven complexation, independent of total Cu. This is the chemical basis for two field observations: (i) Cu deficiency appears on organic-rich, high-pH soils even when total Cu is adequate — the metal is complexed, not absent; (ii) liming can *induce* micronutrient deficiency by shifting metals into organic/oxide-bound forms. The WHAM-type models exist precisely because this speciation cannot be captured by total-element soil tests — the extractant measures the pool, the plant experiences the free ion.

## 12. Applications

Precision agriculture uses soil electrical conductivity, gamma-radiometry, and on-the-go sensors to map variability; variable-rate fertilizer application. Conservation agriculture (no-till, cover crops, rotation) rebuilds SOC and reduces erosion but can concentrate P/K at the surface. Biochar (pyrolyzed biomass) is used as a liming/amendment carrier with mixed evidence for N retention (some studies show priming of N mineralization — outcomes vary by feedstock and soil). Manure management balances nutrient reuse against ammonia/ nitrate losses; anaerobic digestion recovers energy but leaves nutrients in digestate. Saline-sodic soil reclamation combines gypsum, leaching, and drainage — chemically straightforward, hydraulically demanding.

### Case studies

- **Rothamsted Broadbalk (1843–present).** The world's longest-running field experiment, on a silty-clay loam in southern England, established that continuous wheat without fertilizer loses yield progressively (soil-N mining), that NPK applications sustain yield for over 170 years, and — critically for P chemistry — that soils receiving historical P fertilizer retain plant-available P for decades after fertilizer withdrawal ("legacy P"). The Broadbalk data are the primary long-term evidence that soil P is a slow pool, not a simple available/unavailable binary, and that legacy P continues to contribute to runoff decades after application ceased — a key input to modern P-loss regulation.
- **Selenium-deficient soils.** Large regions of the US Great Plains, China, and Finland produce crops with Se below human nutritional requirement; deficiency causes Keshan disease (cardiomyopathy) and Kashin–Beck osteoarthropathy in Se-poor regions. The chemistry is competitive anion chemistry: plant-available Se is predominantly selenate SeO₄²⁻ (oxidized, high-pH soils) or selenite SeO₃²⁻ (reduced, low-pH soils), and selenate uptake is suppressed where sulfate is abundant because SO₄²⁻ and SeO₄²⁻ share transport systems; conversely high-sulfate irrigation waters induce Se deficiency. Liming and Fe/Mn oxide adsorption control selenite availability in acid soils. Biofortification (Se fertilization, Se-enriched yeast) is the standard intervention.
- **Acid sulfate soil drainage.** Coastal mangrove and sulfidic sediments drained for agriculture (documented across Southeast Asia, Sulawesi, and the Mekong delta) undergo the pyrite-oxidation chemistry of §11(b2): stored acidity plus Al³⁺/Fe²⁺ toxicity depress rice yields for decades, and runoff acidifies downstream waterways. Management combines keeping soils flooded, strategic deep drainage to export acidity to a point of controlled neutralization (e.g., anoxic limestone drains that let Fe²⁺ oxidize/precipitate while calcite neutralizes the released acid), and lime at rates of several tonnes per hectare — applications driven entirely by the proton stoichiometry of §11(b2).
- **Paddy iron plaque.** In flooded rice soils, Fe²⁺ diffuses upward from reduced horizons and oxidizes at the oxidized rhizosphere/root surface (and at the soil–water interface) to deposit ferrihydrite/goethite coatings — "iron plaque" — that scavenges phosphate, arsenate (AsO₄³⁻, a phosphate analog), and other oxyanions. The same chemistry that protects roots from Fe²⁺ toxicity concentrates arsenic at the root surface, contributing to rice-grain As — a case where a natural detoxification mechanism creates a food-safety exposure pathway. Rhizosphere pH depression by root exudates and proton release further modulates plaque composition (ferrihydrite at high pH, goethite at lower pH) and its sorptive capacity for phosphate vs. arsenate — the two oxyanions compete for the same surface sites, which is why phosphate management influences As uptake.
- **Precision-agriculture soil mapping.** On-the-go apparent electrical conductivity (ECa) sensors respond primarily to clay content, moisture, and soluble salts; gamma radiometry senses K-bearing clays and U/Th series; EM induction maps field-scale variability. These proxies feed kriging/digital-soil-mapping layers that drive variable-rate fertilizer application. The chemical caveat is that ECa conflates salinity, clay, and moisture — in sodic-irrigated regions it is dominated by salt, elsewhere by texture — so sensor maps must be ground-truthed with soil-test sampling before prescriptive rates are assigned.
- **Tile drainage and the Gulf of Mexico dead zone.** Subsurface tile drainage in the US Corn Belt (Iowa, Illinois, Indiana, Ohio) bypasses the denitrification that would otherwise occur in riparian zones and poorly drained soils, exporting nitrate-N to the Mississippi–Atchafalaya system at fluxes estimated at tens of thousands of tonnes N yr⁻¹ (order-of-magnitude; USGS monitoring networks). The receiving Gulf hypoxic zone averages ~5,000–8,000 km² seasonally (NOAA forecasts; interannual variation is large). The chemical chain is direct: N fertilizer → nitrification (2H⁺ per NH₄⁺ oxidized, §8.2) → nitrate leaching through macropores that bypass soil matrix (the §11(c2) transport model) → riverine flux → estuarine eutrophication. Mitigation is stoichiometric: cover crops (cereal rye) take up residual nitrate in fall when leaching peaks, saturated buffers and bioreactors supply the carbon and anoxia denitrification needs — interventions that restore the denitrification step the tile system removed. It is the largest single agricultural non-point-source contribution to a marine dead zone — an example where soil-chemistry transport physics scales to oceanography.
- **Subsoil liming in Brazil's cerrado.** The Brazilian savanna (cerrado) soils are deep, highly weathered Oxisols: topsoils near-neutralized by decades of liming, but exchangeable Al³⁺ toxicity persists at 20–60 cm depth where roots of no-till crops encounter it — the classic subsoil-acidity problem. Surface lime cannot reach the subsoil within a cropping season (dissolution and downward transport are slow), so "deep liming" places CaCO₃ at 20–30 cm depth by slot placement or incorporation during pasture renovation; rates of ~2–5 t ha⁻¹ at depth are typical in published trials (order-of-magnitude; soil-specific). The chemistry is exactly §11(l) applied below the plow layer: raising subsoil pH from ~4.5 to ~5.5 cuts free Al³⁺ ~40-fold, unlocking root growth into P- and water-rich subsoil horizons. The trade-off is that deep-placed lime is agronomically expensive and slow to show yield response — the payoff arrives over years as roots exploit the amended zone — illustrating that soil-chemistry interventions have characteristic timescales set by transport, not by reaction.
- **Secondary salinization in the Aral Sea basin.** Irrigation of the Amu Darya and Syr Darya deltas, combined with poor drainage, raised shallow water tables and evaporative concentration — soil ECe values across the Aralkum desert margin have been documented in the 10–100 dS m⁻¹ range locally (order-of-magnitude; highly variable by field and season). The chemistry is the §11(g) salt-balance applied at regional scale: irrigation water salts are conserved while water is removed, gypsum and Na-carbonate species precipitate as EC rises, and the residual solution becomes Na-dominated — the same sodicity sequence as §3.2, now at landscape scale with former seabed sediments supplying additional salt (the Aral Sea itself desiccated, exposing ~60,000 km² of saline lakebed that wind-transported salts onto surrounding soils). Reclamation is the gypsum–leaching–drainage triad of §12 applications, but here compounded by the fact that the regional water balance itself was altered by upstream diversions for cotton — a reminder that soil salinity is ultimately a water-resources problem with chemical symptoms.

## 13. Safety and environmental concerns

Soil contamination links D079/D078: heavy metals (Cd, Pb, As, Hg, Cr), persistent organic pollutants, microplastics, and excess nutrients are the main vectors. Phosphate runoff drives eutrophication (D044); nitrate in drinking water above the WHO guideline (~50 mg L⁻¹ as NO₃⁻) causes methemoglobinemia (blue-baby syndrome). Cadmium from phosphate fertilizers accumulates in soil over decades; EU limits phosphate-fertilizer Cd content. Long-term fertilizer experiments (Rothamsted, since 1843) provide the primary evidence base for accumulation rates — their continued funding is a recognized scientific priority.

## 14. Frontier research

- Rhizosphere chemistry at the microscale: root exudate gradients, Fe plaque formation, mycorrhizal P-for-C trading quantified by isotope fluxes.
- Soil organic matter persistence: the MEMS (microbial efficiency–matrix stabilization) hypothesis; mineral–organic associations measured by NanoSIMS and synchrotron techniques.
- N₂O mitigation via nitrification inhibitors, biochar, and legume-cereal mixtures; N-fixation enhancement through engineering rhizobia (still largely pre-commercial).
- Digital soil mapping and AI-assisted nutrient recommendation.
- Salinization under irrigation and climate change; secondary salinization rates in irrigated arid lands.
- Pyrogenic carbon chemistry and its role in long-term C storage.

## 15. Cross-disciplinary connections

Geochemistry supplies phase diagrams and weathering frameworks; microbiology supplies process rates (often the rate-limiting step — thermodynamics predict what can happen, biology decides how fast); hydrology supplies water fluxes; agronomy supplies yield functions; environmental chemistry supplies fate models. The discipline's defining difficulty is coupling fast biological kinetics to slow mineral equilibria across spatial scales from micrometers (root hairs) to watersheds.

## 16. Synthesis — the soil as a reactive interface

Agricultural soil chemistry reduces to one organizing idea: the soil is a charged, redox-stratified, microbially active ion exchanger whose solution composition is simultaneously the product and the regulator of biological transformations. Nutrient management is the applied art of keeping the solution phase inside the plant-availability windows for every element at once — a multi-element, multi-pH, multi-redox constrained optimization performed on a medium that changes daily with weather, tillage, and biology.

## 17. Glossary

- **CEC**: cation exchange capacity, cmol_c kg⁻¹.
- **Base saturation**: percentage of CEC occupied by Ca²⁺+Mg²⁺+K⁺+Na⁺.
- **Gapon convention**: exchange isotherm convention using equivalent concentrations.
- **Nitrification**: NH₄⁺ → NO₂⁻ → NO₃⁻ oxidation by chemoautotrophs.
- **Denitrification**: NO₃⁻/NO₂⁻ reduction to N₂/N₂O/NO under anaerobiosis.
- **Olsen/Bray extracts**: soil-test extractants for plant-available P.
- **SAR**: sodium adsorption ratio, (Na⁺)/√((Ca²⁺+Mg²⁺)/2) with concentrations in mmol L⁻¹.
- **pe**: negative log of electron activity, the redox counterpart of pH.
- **Labile P / stable P**: operationally defined P pools from sequential fractionation.
- **Pyrogenic carbon / biochar**: thermally produced recalcitrant carbonaceous material.
- **Buffer index**: soil-specific resistance to pH change (cmol_c kg⁻¹ per pH unit); sets lime requirement.
- **ESP**: exchangeable sodium percentage; >~15 % causes dispersion.
- **CCE**: calcium-carbonate equivalent, the neutralizing-power rating of liming materials.
- **Non-exchangeable K**: structural/interlayer K released by weathering; the slow-release K pool.

## 18. Major equations (quick reference)

| ID | Equation | Context |
|----|----------|---------|
| EQN-1 | CO₂ + H₂O ⇌ H₂CO₃* ⇌ H⁺ + HCO₃⁻ | soil carbonic acid, pK₁ ≈ 6.35 |
| EQN-2 | H⁺ + HCO₃⁻ ⇌ H₂CO₃* (reverse) | bicarbonate buffering |
| EQN-3 | 2NO₃⁻ + 12H⁺ + 10e⁻ → N₂ + 6H₂O | denitrification (one of several product channels) |
| EQN-4 | NH₄⁺ + 2O₂ → NO₃⁻ + 2H⁺ + H₂O | overall nitrification |
| EQN-5 | NH₄⁺ ⇌ NH₃ + H⁺ | volatilization equilibrium, pKₐ ≈ 9.25 |
| EQN-6 | CaSO₄·2H₂O + 2NaX → CaX₂ + Na₂SO₄ + 2H₂O | sodic soil reclamation |
| EQN-7 | CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O | liming neutralization |
| EQN-8 | N₂ + 8H⁺ + 8e⁻ + 16ATP → 2NH₃ + H₂ + 16ADP + 16Pᵢ | nitrogenase |
| EQN-9 | 5CH₂O + 4NO₃⁻ + 4H⁺ → 2N₂ + 5CO₂ + 7H₂O | denitrification carbon balance (1.25 mol C per mol NO₃⁻-N) |
| EQN-10 | LR [t CaCO₃ ha⁻¹] ≈ acidity [cmol_c kg⁻¹] × ~1.2 (20 cm mineral soil; corrected for target pH via buffer index) | lime requirement (first-order estimate) |

## 19. Bibliography (foundational sources)

- Sparks, D. L. *Environmental Soil Chemistry*, 2nd ed., Academic Press, 2003 — standard graduate text for §§3–9.
- Sumner, M. E. (ed.), *Handbook of Soil Science*, CRC Press — comprehensive reference for analytical methods and properties.
- Haygarth, P. M. & Jarvis, S. C., "Soil phosphorus dynamics and agronomic management," *Soil Use and Management* 10 (1994) — P fate review.
- IPCC, *2019 Refinement to the 2006 IPCC Guidelines for National Greenhouse Gas Inventories*, Vol. 4 Ch. 11 — N₂O emission factors and soil C accounting.
- Bünemann, E. K. et al., "Phosphorus and sulphur","nitrogen" chapters in *Soil Biology* series — biogeochemical process reviews.
- Sylvan, J. B. et al., "Applications of elemental and isotopic imaging in soil science," *Soil Biology and Biochemistry* (2019–2021 reviews) — micro-scale methods.
- von Uexkull & Mutert, *Alkalinity and Soil Fertility*, IPI, 1995 — base-cation and liming theory.
- Note: specific numeric ranges in §§5–11 are order-of-magnitude and should be verified against the cited primary sources before republication.
