---
domain_id: MMC-10-053
title: Respiration, Fermentation, and Anaerobic Energy Conservation — Electron Transport Chains, ATP Synthase, and Methanogenesis
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p9-11
keywords: [electron transport chain, ETC, oxidative phosphorylation, ATP synthase, proton motive force, chemiosmosis, fermentation, anaerobic respiration, denitrification, sulfate reduction, methanogenesis, acetogenesis, hydrogenotrophy, electron donor, electron acceptor, P/O ratio]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/10_MICROBIAL_METABOLISM/CH053_RESPIRATION_FERMENTATION_AND_ANAEROBIC_ENERGY_CONSERVATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Respiration, Fermentation, and Anaerobic Energy Conservation — Electron Transport Chains, ATP Synthase, and Methanogenesis

## Abstract

Energy conservation in microbes is ultimately about moving electrons from donors to acceptors and capturing the free-energy drop. This chapter details the electron transport chains (ETCs) of bacteria and archaea — from the aerobic respiratory chain of *E. coli* through the alternative anaerobic chains (denitrification, sulfate reduction, fumarate respiration) to the unusual energy-conserving systems of methanogens and acetogens — together with the rotary ATP synthases that convert proton motive force into ATP, the diversity of fermentation pathways that regenerate NAD⁺ without external acceptors, and the thermodynamic and mechanistic principles governing how much energy each strategy yields. Special attention is given to how the same electron-transfer chemistry supports wildly different ecologies, from human pathogens to deep-sea vent microbes. [ESTABLISHED]

## Keywords

Electron transport chain; oxidative phosphorylation; ATP synthase; proton motive force; chemiosmosis; fermentation; anaerobic respiration; denitrification; sulfate reduction; methanogenesis; acetogenesis; hydrogenotrophy; electron donor; electron acceptor; P/O ratio; F-type ATPase; A-type ATPase.

## 1. The Universal Logic of Energy Conservation

All microbial energy conservation reduces to three steps [ESTABLISHED]:

1. **Electron transfer:** electrons flow from a donor (NADH, succinate, H₂, NH₃, H₂S, Fe²⁺) to an acceptor (O₂, NO₃⁻, SO₄²⁻, CO₂, fumarate) through a series of redox carriers embedded in or associated with the membrane.
2. **Proton translocation:** the energy released by electron transfer is used to pump protons (or Na⁺ ions) across the membrane, generating an electrochemical gradient — the proton motive force (pmf).
3. **ATP synthesis:** the pmf drives a rotary ATPase (ATP synthase) that phosphorylates ADP to ATP.

This is **chemiosmosis** — Peter Mitchell's Nobel-prize-winning hypothesis, now confirmed across bacteria, archaea, and eukarya [ESTABLISHED]. The pmf is a universal currency: it powers ATP synthesis, secondary active transport (nutrient uptake), flagellar rotation, and ATP-dependent processes [ESTABLISHED].

## 2. The Aerobic Electron Transport Chain

The aerobic ETC of bacteria (best characterized in *E. coli*) consists of four major complexes [ESTABLISHED]:

- **Complex I (NADH dehydrogenase, Nuo):** oxidizes NADH → NAD⁺ + H⁺ + 2e⁻; pumps 4 H⁺ per NADH oxidized; contains FMN and multiple iron-sulfur clusters [ESTABLISHED].
- **Complex II (succinate dehydrogenase, Sdh):** oxidizes succinate → fumarate; feeds electrons into the quinone pool without pumping protons [ESTABLISHED].
- **Ubiquinone (Q, coenzyme Q):** a lipid-soluble quinone that shuttles electrons from Complex I/II to Complex III; exists as ubiquinol (QH₂) when reduced [ESTABLISHED].
- **Complex III (cytochrome bc₁):** oxidizes QH₂, reduces cytochrome c, and pumps protons via the Q-cycle (a mechanism that effectively moves 2 H⁺ per electron) [ESTABLISHED].
- **Complex IV (cytochrome c oxidase, Cox):** oxidizes cytochrome c and reduces O₂ to H₂O; pumps protons and consumes additional protons from the cytoplasm (scalar protons) to form water [ESTABLISHED].
- **ATP synthase (F₀F₁):** uses the proton gradient to synthesize ATP [ESTABLISHED].

**Electron flow:** NADH → Complex I → Q → Complex III → cytochrome c → Complex IV → O₂ [ESTABLISHED]. Succinate enters at Complex II [ESTABLISHED].

**Proton translocation:** Complex I pumps 4 H⁺/NADH; Complex III effectively pumps 4 H⁺ per 2e⁻ (via Q-cycle); Complex IV pumps 2 H⁺ per 2e⁻ plus consumes 2 scalar protons for water formation [ESTABLISHED]. Total ~10 H⁺ per NADH oxidized in *E. coli* [ESTABLISHED].

**ATP yield:** The ATP synthase has ~10 c-subunits in the rotor (c-ring); ~4 H⁺ per ATP are needed (3 for rotation + 1 for Pi/H⁺ symport) [ESTABLISHED]. The P/O ratio — ATP per O atom reduced — is ~2.5 for NADH and ~1.5 for FADH₂ in bacteria [ESTABLISHED]. Complete oxidation of glucose yields ~30–38 ATP depending on shuttle systems and P/O ratios [ESTABLISHED].

## 3. Alternative Electron Transport Chains

Bacteria possess diverse ETCs adapted to different electron donors and acceptors [ESTABLISHED]:

### 3.1 Anaerobic respiration

- **Denitrification:** NO₃⁻ → NO₂⁻ → NO → N₂O → N₂; catalyzed by nitrate reductase (Nar), nitrite reductase (Nir), nitric oxide reductase (Nor), and nitrous oxide reductase (Nos); generates pmf via menaquinone-mediated electron transport; important in soil, wastewater, and the nitrogen cycle [ESTABLISHED].
- **Sulfate reduction:** SO₄²⁻ → SO₃²⁻ → H₂S; dissimilatory sulfate-reducing bacteria (*Desulfovibrio*, *Desulfobacter*) use menaquinone and cytochromes; H₂ or organic donors are common; globally important in marine sediments [ESTABLISHED].
- **Fumarate respiration:** fumarate → succinate via fumarate reductase; common in enteric bacteria under anaerobic conditions; menaquinol is the electron donor [ESTABLISHED].
- **Iron reduction:** Fe³⁺ → Fe²⁺; *Geobacter* and *Shewanella* use extracellular electron transfer via outer-membrane cytochromes and conductive pili (nanowires) to reduce insoluble iron oxides [ESTABLISHED].
- **Chlorate/perchlorate reduction:** ClO₃⁻ → Cl⁻; used in bioremediation [ESTABLISHED].
- **Arsenate reduction:** As(V) → As(III); detoxification and energy conservation [ESTABLISHED].

### 3.2 Chemolithotrophic ETCs

- **Nitrifiers:** ammonia oxidizers use hydroxylamine oxidoreductase and cytochrome c; nitrite oxidizers use nitrite oxidoreductase; both are inverted ETCs that generate pmf while oxidizing inorganic substrates [ESTABLISHED].
- **Sulfur oxidizers:** use the Sox pathway or reverse sulfite oxidation; generate pmf via menaquinone [ESTABLISHED].
- **Iron oxidizers:** oxidize Fe²⁺ at the outer membrane or periplasm; reverse electron transport needed to generate NADH [ESTABLISHED].
- **Hydrogen oxidizers:** use hydrogenases feeding electrons into the quinone pool [ESTABLISHED].

### 3.3 Unusual energy conservation

- **Electron bifurcation:** a recently discovered mechanism where a single enzyme (e.g., EtfAB, hydrogenases) couples two electron transfers — one exergonic, one endergonic — using flavin-based bifurcation; allows energy conservation from very low-potential reactions [EMERGING].
- **Sodium motive force:** some alkaliphiles, halophiles, and bacteria use Na⁺ instead of H⁺ for pmf and ATP synthesis; Na⁺-translocating ATP synthases and Na⁺ pumps are found in *Alkaligenes*, *Propionigenium* (which uses a Na⁺-translocating decarboxylase for ATP synthesis), and alkaliphilic *Bacillus* [ESTABLISHED].
- **Rnf complexes:** Rhodobacter nitrogen fixation complex (Rnf) couples ferredoxin oxidation to Na⁺ or H⁺ translocation, generating pmf for nitrogen fixation [ESTABLISHED].
- **Ech (energy-converting hydrogenase):** couples H₂ oxidation to H⁺ or Na⁺ translocation in methanogens and acetogens [ESTABLISHED].

## 4. ATP Synthase: The Rotary Motor

ATP synthase is a molecular turbine conserved across all domains [ESTABLISHED]:

- **Structure:** two domains — F₀ (membrane-integrated, contains the proton channel and c-ring rotor) and F₁ (cytoplasmic, contains the catalytic α₃β₃ hexamer) [ESTABLISHED].
- **Mechanism:** protons flow through F₀, rotating the c-ring and the γ shaft; γ rotation drives conformational changes in β subunits — binding ADP + Pi (β-empty), catalysis (β-tight), and ATP release (β-open) — the **binding change mechanism** [ESTABLISHED]. One full rotation (360°) produces 3 ATP [ESTABLISHED].
- **Direction:** ATP synthesis is reversible — the same enzyme can hydrolyze ATP to pump protons, maintaining pmf when electron transport is insufficient (e.g., fermenting cells, or cells adapting to anaerobiosis) [ESTABLISHED].
- **Archaeal A-type ATPase:** homologous to eukaryotic V-type ATPases rather than bacterial F-type; also rotary and pmf-driven; found in archaea [ESTABLISHED].
- **V-type ATPases in bacteria:** some bacteria have V-type ATPases that pump protons out (using ATP) to maintain pmf or cytoplasmic pH — opposite direction from F-type [ESTABLISHED].

## 5. Fermentation: Energy Without Membranes

When no external electron acceptor is available, fermentative microbes regenerate NAD⁺ by transferring electrons to organic end products, generating ATP by substrate-level phosphorylation [ESTABLISHED]. Fermentation is fast but inefficient — typically 2–4 ATP per glucose versus ~30 for respiration [ESTABLISHED].

### 5.1 Major fermentation types

- **Lactic acid fermentation:** pyruvate → lactate (homolactic, *Streptococcus*, *Lactobacillus*) or lactate + ethanol/CO₂ (heterolactic, *Leuconostoc*) [ESTABLISHED].
- **Mixed acid fermentation:** *E. coli* produces lactate, acetate, formate, ethanol, succinate, and CO₂ via pyruvate formate-lyase and branched pathways [ESTABLISHED].
- **Butyric acid fermentation:** *Clostridium* produces butyrate + acetate + CO₂ + H₂ [ESTABLISHED].
- **Propionic acid fermentation:** *Propionibacterium* converts lactate to propionate via the succinate or acrylate pathway [ESTABLISHED].
- **Alcoholic fermentation:** yeast produces ethanol + CO₂ via pyruvate decarboxylase and alcohol dehydrogenase [ESTABLISHED].
- **Stickland reaction:** clostridia ferment paired amino acids (one oxidized, one reduced) for energy [ESTABLISHED].
- **Acetone-butanol-ethanol (ABE):** *Clostridium acetobutylicum* produces solvents; historically important for industrial fermentation [ESTABLISHED].

### 5.2 Anaerobic energy conservation beyond fermentation

Some anaerobes generate pmf without oxygen using alternative mechanisms [ESTABLISHED]:

- **Anaerobic respiration** (see §3.1): fumarate, nitrate, sulfate, etc. as acceptors [ESTABLISHED].
- **Methanogenesis:** CO₂ + 4 H₂ → CH₄ + 2 H₂O; the pathway involves methyl transfer, methanofuran, tetrahydromethanopterin, and methyl-coenzyme M reductase (MCR); generates pmf via sodium translocation [ESTABLISHED].
- **Acetogenesis:** CO₂ + H₂ → acetate via the Wood-Ljungdahl pathway; the pathway includes a Na⁺-translocating methyltransferase (Mtr) and a proton-translocating complex; *Moorella thermoacetica* and *Acetobacterium woodii* are model organisms [ESTABLISHED].
- **Syntrophy:** two organisms cooperate — one produces H₂ or formate that the other consumes, pulling otherwise unfavorable reactions forward; essential in anaerobic digestion and methanogenic ecosystems [ESTABLISHED].

## 6. Energy Yields and Metabolic Economics

The ATP yield varies enormously by strategy [ESTABLISHED]:

- **Aerobic respiration:** ~30–38 ATP/glucose [ESTABLISHED].
- **Anaerobic respiration:** ~10–25 ATP/glucose depending on acceptor [ESTABLISHED].
- **Fermentation:** 2–4 ATP/glucose [ESTABLISHED].
- **Methanogenesis:** ~1–2 ATP per CO₂ reduced to CH₄ (very low efficiency, but allows growth on H₂+CO₂ alone) [ESTABLISHED].
- **Acetogenesis:** ~0.5–1 ATP per acetate formed [ESTABLISHED].
- **Photophosphorylation:** variable, depends on light intensity and pigment [ESTABLISHED].

The low yields of anaerobic metabolism explain why anaerobes are often slow-growing, oligotrophic, or specialized; but they dominate anoxic environments (sediments, gut, deep subsurface) where oxygen is absent [ESTABLISHED]. The energetic cost of maintenance (protein turnover, membrane potential, motility) can exceed growth yield in oligotrophic conditions — a key constraint on microbial ecology [ESTABLISHED].

## 7. Regulation of Energy Metabolism

Energy metabolism is tightly regulated to match substrate availability and growth demands [ESTABLISHED]:

- **Catabolite repression:** preferred substrates (glucose) repress genes for secondary substrates via CRP-cAMP (in *E. coli*), CcpA (in Gram-positives), or equivalent systems [ESTABLISHED].
- **Oxygen regulation:** FNR and ArcAB sense oxygen and switch between aerobic and anaerobic metabolism; FNR is an oxygen-sensitive transcription factor that activates anaerobic genes; ArcAB senses respiratory chain redox state [ESTABLISHED].
- **Electron acceptor regulation:** nitrate, fumarate, and other acceptors induce specific reductases when present; the cell uses the acceptor that yields the most energy [ESTABLISHED].
- **Feedback inhibition:** NADH/NAD⁺ ratio, ATP/ADP ratio, and intermediate levels regulate dehydrogenases and ETC components [ESTABLISHED].
- **Two-component systems:** EnvZ/OmpR, PhoR/PhoB, NtrB/NtrC regulate nutrient-specific metabolism in response to environmental signals [ESTABLISHED].

## 8. Pathological and Applied Implications

Energy metabolism is a major antibiotic target: ** ETC inhibitors** (e.g., bedaquiline targets mycobacterial ATP synthase; cyanide inhibits cytochrome oxidase), **fermentation inhibitors** (e.g., lactate dehydrogenase inhibitors), and **anaerobic metabolism inhibitors** (e.g., metronidazole is activated by reduction in anaerobes to a toxic radical) [ESTABLISHED]. Understanding energy metabolism is also essential for industrial fermentation — controlling redox balance (NADH/NAD⁺), oxygen transfer, and product yields in bioreactors is a central challenge [ESTABLISHED].

## 9. Energy Conservation in Unusual Environments

Microbial energy conservation is adapted to extreme conditions [ESTABLISHED]:

- **Alkaliphiles:** maintain pmf in alkaline environments (pH >9) where the proton gradient is unfavorable; use sodium motive force (Na⁺-translocating ATP synthases and pumps), specialized cell wall structures (Na⁺-permeable pores), and reversed membrane potential [ESTABLISHED]. *Bacillus alcalophilus* and *Natronomonas* are models [ESTABLISHED].
- **Acidophiles:** maintain internal pH ~6 while external pH is ~1–3; use reversed membrane potential (inside positive), specialized proton pumps, and acid-stable enzymes [ESTABLISHED].
- **Halophiles:** use K⁺-based or Na⁺-based pmf; high salt concentrations affect membrane potential and enzyme stability; compatible solutes (KCl, glycine betaine, ectoine) balance osmolarity [ESTABLISHED].
- **Psychrophiles:** energy metabolism is slowed by low temperature; membranes are more unsaturated; enzymes have higher kcat at low temperature; some use antifreeze proteins [ESTABLISHED].
- **Thermophiles/hyperthermophiles:** use ether-linked membranes, thermostable enzymes, and novel ETCs; some use iron-sulfur clusters that are stable at high temperature [ESTABLISHED].
- **Barophiles (piezophiles):** adapted to high pressure with unsaturated fatty acids and pressure-stabilized proteins; membrane fluidity is maintained at high pressure [ESTABLISHED].
- **Radiation-resistant microbes** (*Deinococcus radiodurans*): exceptional DNA repair allows survival of extreme radiation; energy metabolism is conventional but repair is extraordinary [ESTABLISHED].

These adaptations demonstrate that the fundamental logic of energy conservation (electron transfer → ion gradient → ATP) is universal, but the molecular implementation is exquisitely tuned to each environment [ESTABLISHED].

## 10. The Evolution of Energy Conservation

Energy conservation mechanisms have deep evolutionary roots and have been modified repeatedly [ESTABLISHED]:

- **Chemiosmosis** is ancient — the proton motive force is used by bacteria, archaea, and eukarya, suggesting it was present in the last universal common ancestor (LUCA) [EMERGING].
- **ATP synthases** diverged early: bacterial F-type and archaeal/eukaryotic A-type ATPases are homologous but distinct; V-type ATPases (proton pumps) are found in some bacteria and eukarya [ESTABLISHED].
- **Electron transport chains** diversified independently in different lineages; the aerobic ETC of mitochondria derives from alphaproteobacteria; chloroplast ETCs from cyanobacteria [ESTABLISHED].
- **Anaerobic respiration** predates aerobic respiration; the ability to use alternative electron acceptors (nitrate, sulfate, fumarate) likely evolved before oxygen became abundant [ESTABLISHED].
- **Methanogenesis** is archaeal-specific and may have evolved early; acetogenesis is bacterial and may have contributed to early carbon cycling [ESTABLISHED].
- **Photophosphorylation** evolved independently in bacteria (anoxygenic) and cyanobacteria (oxygenic); rhodopsin phototrophy may be even older [EMERGING].

The diversity of energy conservation mechanisms reflects billions of years of evolution under varying redox conditions — from anoxic early Earth to oxygenated modern environments — and explains why microbes can exploit every conceivable energy source [ESTABLISHED].

## 11. Anaerobic Digestion and Syntrophic Metabolism

Anaerobic digestion — the microbial degradation of organic matter to methane and CO₂ — is a cascade of syntrophic interactions that converts waste to biogas [ESTABLISHED]. The process involves four stages [ESTABLISHED]:

1. **Hydrolysis:** extracellular enzymes (cellulases, proteases, lipases) break down complex polymers to monomers [ESTABLISHED].
2. **Acidogenesis:** fermentative bacteria convert monomers to volatile fatty acids (acetate, propionate, butyrate), alcohols, and H₂/CO₂ [ESTABLISHED].
3. **Acetogenesis:** acetogens convert H₂ + CO₂ or organic acids to acetate via the Wood-Ljungdahl pathway [ESTABLISHED].
4. **Methanogenesis:** methanogens convert acetate, H₂/CO₂, or methylated compounds to CH₄ [ESTABLISHED].

**Syntrophy** is the key to anaerobic digestion: the acidogenic bacteria produce H₂, which inhibits their own metabolism if it accumulates; methanogens consume H₂, keeping its concentration low and pulling the thermodynamically unfavorable reactions forward [ESTABLISHED]. This interspecies electron transfer is essential — without methanogens, acidogenesis stalls; without acidogens, methanogens starve [ESTABLISHED]. Direct interspecies electron transfer (DIET) via conductive pili or cytochromes is an emerging mechanism that may be more efficient than H₂ transfer [EMERGING].

Anaerobic digestion is widely used in wastewater treatment (see Part XXI), biogas production, and organic waste management [ESTABLISHED]. The efficiency and stability of the process depend on maintaining syntrophic balance — a challenge in industrial applications [ESTABLISHED].

## 12. Bioenergetics of Pathogens and Opportunists

Energy metabolism is central to pathogenesis and host adaptation [ESTABLISHED]:

- **Intracellular pathogens:** *Mycobacterium tuberculosis* switches between aerobic respiration (in macrophages) and fermentation-like metabolism (in hypoxic granulomas); its ability to survive low-oxygen conditions enables persistence [ESTABLISHED].
- **Facultative anaerobes:** *Salmonella* and *E. coli* switch between respiration and fermentation depending on host environment; this metabolic flexibility aids infection [ESTABLISHED].
- **Obligate anaerobes:** *Clostridium*, *Bacteroides*, and *Prevotella* dominate the gut microbiome; their fermentation products (SCFAs) influence host health [ESTABLISHED].
- **Parasites:** *Plasmodium* uses glycolysis in erythrocytes (no mitochondria); *Trypanosoma* uses glycosomal glycolysis; *Giardia* lacks mitochondria and uses cytoplasmic glycolysis [ESTABLISHED].
- **Biofilm cells:** cells in biofilms switch to fermentation or anaerobic respiration in oxygen-depleted zones; this contributes to antibiotic tolerance [ESTABLISHED].

Understanding pathogen energy metabolism is essential for drug development — many antibiotics target energy-conserving processes (ETC, ATP synthesis, fermentation) — and for predicting treatment outcomes [ESTABLISHED].

## 13. Industrial and Environmental Applications

Energy conservation mechanisms have direct industrial and environmental applications [ESTABLISHED]:

- **Wastewater treatment:** activated sludge uses aerobic respiration; anaerobic digestion uses methanogenesis and acetogenesis to produce biogas; denitrification removes nitrogen [ESTABLISHED].
- **Bioremediation:** microbes respire on pollutants — iron-reducing bacteria degrade chlorinated solvents; sulfate-reducing bacteria precipitate heavy metals; denitrifiers remove nitrate from groundwater [ESTABLISHED].
- **Biofuels:** fermentation produces ethanol, butanol, and organic acids; acetogenesis and methanogenesis convert syngas or CO₂/H₂ to fuels and chemicals [ESTABLISHED].
- **Microbial fuel cells:** bacteria transfer electrons to electrodes during respiration, generating electricity; used for wastewater treatment and energy harvesting [EMERGING].
- **Bioprocessing:** fermentation is the basis of food production (bread, cheese, yogurt, beer, wine) and industrial chemicals [ESTABLISHED].

Energy metabolism is thus not just a biological curiosity but an engineering target — controlling respiration, fermentation, and electron transfer is central to biotechnology [ESTABLISHED].

## 14. Conclusion and Synthesis

Respiration, fermentation, and anaerobic energy conservation represent the spectrum of microbial energy strategies, all built on the universal logic of electron transfer → proton translocation → ATP synthesis. The aerobic ETC is the most efficient but requires oxygen; anaerobic respiration trades yield for flexibility; fermentation sacrifices yield for simplicity; and methanogenesis/acetogenesis exploit the most reduced carbon (CO₂) with the lowest yields — yet they dominate anoxic ecosystems [ESTABLISHED]. The diversity of ETCs, ATP synthases, and fermentation products reflects billions of years of evolutionary tuning to every conceivable redox environment on Earth [ESTABLISHED].

## Cross-References

- Chapter 50 (Nutrition and Energy Metabolism; MMC-10-050) — trophic classifications and oxygen requirements
- Chapter 51 (Phototrophy and Chemolithotrophy; MMC-10-051) — light and inorganic energy
- Chapter 52 (Central Carbon Metabolism; MMC-10-052) — glycolysis, TCA, and carbon flow
- Chapter 54 (Autotrophy and Nitrogen Fixation; MMC-10-054) — CO₂ fixation and N₂ fixation
- Division 27 (Biogeochemistry) — elemental cycles and microbial roles
- Division 49 (Wastewater Treatment) — anaerobic digestion and biogas
- Division 61 (Extremophiles) — extremophile energy metabolism

## References / Further Reading

- Nicholls DG, Ferguson SJ. (2013) *Bioenergetics* (4th ed., Academic Press)
- Unden G, Bongaerts J. (1997) *Biochim Biophys Acta* 1320:217 — alternative electron acceptors
- Schink B, Stams AJM. (2013) *Annu Rev Microbiol* 67:455 — syntrophy and methanogenesis
- Thauer RK, et al. (2008) *Nat Rev Microbiol* 6:579 — energy conservation in anaerobes
- Ferry JG. (1995) *Methods Enzymol* 259:83 — methanogenesis biochemistry
- Ragsdale SW. (2008) *Crit Rev Biochem Mol Biol* 43:165 — Wood-Ljungdahl pathway
- Madigan MT, Martinko JM, Parker J. (2018) *Brock Biology of Microorganisms* — standard textbook
- Hinkle PC, et al. (1991) *FASEB J* 5:2175 — chemiosmotic coupling review
- Trumpower BL. (1994) *Biochim Biophys Acta* 1275:245 — protonmotive force and ATP synthesis
