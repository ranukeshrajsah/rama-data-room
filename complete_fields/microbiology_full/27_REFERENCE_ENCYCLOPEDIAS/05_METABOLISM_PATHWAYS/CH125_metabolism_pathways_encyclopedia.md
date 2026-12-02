---
domain_id: MMC-27-125
title: "Metabolism and Pathways Encyclopedia: Catabolic and Anabolic Pathway Records with Database Identifiers"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p27-28
keywords: [metabolism, metabolic pathways, glycolysis, Entner-Doudoroff, pentose phosphate, TCA cycle, electron transport chain, ATP synthase, fermentation, photosynthesis, chemolithotrophy, nitrogen fixation, carbon fixation, methanogenesis, anammox, KEGG, MetaCyc, BRENDA]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/27_REFERENCE_ENCYCLOPEDIAS/05_METABOLISM_PATHWAYS/CH125_metabolism_pathways_encyclopedia.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Metabolism and Pathways Encyclopedia: Catabolic and Anabolic Pathway Records with Database Identifiers

## Abstract

Metabolism is the network of enzyme-catalyzed transformations that converts nutrients into energy, biomass, and waste; pathways are its functional modules. This encyclopedia chapter catalogs the canonical metabolic pathways of bacteria, archaea, fungi, protozoa, and microalgae as structured records—each entry recording the chemistry, cofactors, enzymes, energetics, taxonomic distribution, exemplar organisms, and authoritative database identifiers (KEGG pathway map numbers, MetaCyc pathway IDs, BRENDA enzyme entries, EC numbers). Coverage spans central carbon metabolism (glycolysis variants, Entner–Doudoroff, pentose phosphate, TCA and glyoxylate shunts, gluconeogenesis), energy conservation (electron transport chains, ATP synthases, fermentation), autotrophic carbon fixation (Calvin–Benson–Bassham, reductive TCA, Wood–Ljungdahl, hydroxypropionate cycles), nitrogen and sulfur metabolism (nitrogen fixation, nitrification, denitrification, assimilatory sulfate reduction, dissimilatory sulfate/sulfur reduction), and specialized pathways (methanogenesis, anammox, methylotrophy, secondary metabolism). The chapter complements Part X (Divisions 21–22), Part XII Division 27 (biogeochemistry), and Part XVI biogeochemical cycles, and provides the vocabulary for the metabolomics and systems-biology parts.

## Keywords

metabolism, metabolic pathways, glycolysis, Entner-Doudoroff, pentose phosphate, TCA cycle, glyoxylate shunt, electron transport chain, ATP synthase, fermentation, photosynthesis, chemolithotrophy, nitrogen fixation, carbon fixation, methanogenesis, anammox, KEGG, MetaCyc, BRENDA

## 1. Pathway Records: Conventions

A pathway record in this encyclopedia carries: (i) a name and synonyms; (ii) the net reaction and stoichiometry; (iii) key enzymes with EC numbers; (iv) cofactors and energetic cost/yield; (v) organism distribution; (vi) exemplar organisms; and (vii) database cross-references—KEGG map (e.g., map00010 glycolysis, map00020 TCA, map00190 photosynthesis, map00680 methane metabolism), MetaCyc pathway identifiers (e.g., GLYCOLYSIS-PWY, TCA, CALVIN-CYCLE-PWY), and BRENDA enzyme entries [ESTABLISHED]. Pathway maps in KEGG/MetaCyc are the corpus's canonical references; claims below cite them implicitly.

## 2. Central Carbon Catabolism

### 2.1 Glycolysis (Embden–Meyerhof–Parnas)

The EMP pathway converts glucose to two pyruvate with net 2 ATP and 2 NADH per glucose: hexokinase (EC 2.7.1.1) → phosphofructokinase (PFK, EC 2.7.1.11, the committed step) → aldolase → triose phosphate isomerase → glyceraldehyde-3-phosphate dehydrogenase → phosphoglycerate kinase → phosphoglycerate mutase → enolase → pyruvate kinase (EC 2.7.1.40) [ESTABLISHED]. In *E. coli* K-12, the *pts* glucose-PTS system imports and phosphorylates glucose to glucose-6-phosphate, feeding glycolysis [ESTABLISHED]. Regulated by PFK (allosterically inhibited by ATP/PEP, activated by AMP/ADP/Fructose-2,6-bisP) and the cAMP–CRP global regulator under glucose repression [ESTABLISHED]. Fungi (*S. cerevisiae*) use the same pathway with compartmentalization differences; some protozoa (*Giardia*, *Trichomonas*) lack mitochondria and rely on substrate-level phosphorylation only [ESTABLISHED].

### 2.2 Entner–Doudoroff and pentose phosphate pathways

The Entner–Doudoroff (ED) pathway bypasses PFK: glucose-6-P → 6-phosphogluconate → 2-keto-3-deoxy-6-phosphogluconate (KDPG) → glyceraldehyde-3-P + pyruvate via KDPG aldolase (EC 4.1.2.14); it yields 1 ATP + 1 NADPH + 1 NADH per glucose and predominates in pseudomonads (*Pseudomonas aeruginosa* PAO1) and many Gram-negatives [ESTABLISHED]. The pentose phosphate pathway (PPP) oxidizes glucose-6-P to ribulose-5-P generating 2 NADPH per G6P and provides ribose-5-P for nucleotide synthesis; it operates in oxidative and non-oxidative (transketolase/transaldolase) branches [ESTABLISHED]. Many bacteria use ED + PPP rather than full EMP; *Mycobacterium tuberculosis* uses a hybrid PPP with a noncanonical oxidative branch [ESTABLISHED].

### 2.3 TCA cycle and variants

The tricarboxylic acid (Krebs) cycle oxidizes acetyl-CoA to 2 CO₂ with 3 NADH, 1 FADH₂, 1 GTP/ATP per turn; key enzymes: citrate synthase (EC 2.3.3.1), isocitrate dehydrogenase (NAD⁺- or NADP⁺-dependent), α-ketoglutarate dehydrogenase, succinyl-CoA synthetase, succinate dehydrogenase, fumarase, malate dehydrogenase [ESTABLISHED]. Variants include the glyoxylate shunt (isocitrate lyase + malate synthase bypassing decarboxylation steps, enabling growth on acetate/fatty acids; essential in *M. tuberculosis* persistence and plant pathogens), the reductive TCA (rTCA) cycle used for autotrophic CO₂ fixation in some bacteria/archaea, and the incomplete TCA in many anaerobes and pathogens (*S. aureus* lacks α-ketoglutarate dehydrogenase) [ESTABLISHED].

### 2.4 Gluconeogenesis, fermentation, and mixed-acid metabolism

Gluconeogenesis reverses glycolysis using pyruvate carboxylase, PEP carboxykinase, fructose-1,6-bisphosphatase, and glucose-6-phosphatase—bypassing irreversible steps; its reciprocal regulation with glycolysis (PFK-1 vs FBPase-1 via Fructose-2,6-bisphosphate) is a core metabolic-control paradigm [ESTABLISHED]. Fermentation regenerates NAD⁺ without external electron acceptors: mixed-acid fermentation in *E. coli* (formate, acetate, lactate, succinate, ethanol via PFL/LDH/ADH), homolactic fermentation in *Lactobacillus* and streptococci (only lactate), butanediol fermentation in *Enterobacter* and *Bacillus*, acetone–butanol–ethanol (ABE) in *Clostridium acetobutylicum*, propionic acid fermentation in *Propionibacterium*, and alcoholic fermentation in *S. cerevisiae* (pyruvate decarboxylase + alcohol dehydrogenase) [ESTABLISHED]. Archaea use distinct fermentations: methanogenesis (below) and unusual pathways such as the Embden–Meyerhof variant in *Thermococcus* [ESTABLISHED].

### 2.5 Global metabolic regulation

Central metabolism is coordinated by global regulators: catabolite repression (CRP-cAMP in *E. coli*, CcpA in *B. subtilis* and many Gram-positives) prioritizes preferred carbon sources (glucose via PTS, lactose via LacY); the stringent response (ppGpp synthesized by RelA/SpoT) reallocates transcription from rRNA to amino-acid biosynthesis under starvation; two-component systems (ArcB/ArcA redox sensing, Fnr oxygen sensing, Res two-component for envelope stress) adjust metabolism to environment [ESTABLISHED]. In cyanobacteria, the NtcA and LexA regulators and light-responsive two-component systems (PixJ/PixI, Cph1/Cph2) coordinate carbon fixation with light and nitrogen status [ESTABLISHED]. These layers are annotated in RegulonDB and EcoCyc and are the basis of genome-scale regulatory models [ESTABLISHED].

### 2.6 Metabolism of anaerobes, parasites, and symbionts

Anaerobic metabolism eliminates the need for terminal oxidases: fermentative bacteria regenerate NAD⁺ via organic products, while anaerobic respirers use nitrate, fumarate, or other acceptors [ESTABLISHED]. Intracellular parasites (*Chlamydia*, *Rickettsia*, *Mycoplasma*, *Plasmodium*) have undergone reductive genome evolution, losing biosynthetic pathways and becoming auxotrophic for amino acids, nucleotides, and lipids supplied by the host cell [ESTABLISHED]. *Plasmodium* blood stages ferment glucose to lactate (only ~10% of glucose energy extracted aerobically); its apicoplast retains a relict plastid metabolism targeted by atovaquone and fosmidomycin (DOXP pathway) [ESTABLISHED]. Endosymbionts (*Buchnera* in aphids, *Wigglesworthia* in tsetse flies, *Candidatus Carsonella*) have genomes shrunk to ~160–700 kb retaining only essential metabolic genes—providing amino acids or vitamins to hosts [ESTABLISHED]. These reductive metabolic strategies are key to understanding pathogen drug targets and symbiont dependence [ESTABLISHED].

## 3. Energy Conservation

### 3.1 Electron transport chains and ATP synthase

The proton-motive force (PMF, Δp = Δψ − ZΔpH) drives ATP synthesis via the F₀F₁-ATP synthase (EC 3.6.3.14); bacteria have the same rotary mechanism as mitochondria but inverted orientation [ESTABLISHED]. Respiratory chains vary: *E. coli* uses NADH dehydrogenase I/II (Nuo/NDH-2), ubiquinone, cytochrome bo₃ or bd oxidases; *M. tuberculosis* uses a branched menaquinone-based chain including the bd-type cytochrome and alternative oxidases [ESTABLISHED]. Some bacteria use sodium-motive force instead (e.g., *Vibrio* Na⁺-coupled NADH dehydrogenase and flagellar motor; *Propionigenium modestum* uses a Na⁺-translocating ATP synthase decarboxylase) [ESTABLISHED]. Anaerobic respiration uses alternative acceptors: nitrate (Nar), fumarate (Frd), dimethyl sulfoxide (Dms), trimethylamine N-oxide (Tor), tetrathionate, and metal oxides (iron, manganese) [ESTABLISHED].

### 3.2 Substrate-level phosphorylation and fermentation energetics

Substrate-level phosphorylation (SLP) generates ATP directly via kinase/phosphotransferase reactions (e.g., phosphoglycerate kinase, pyruvate kinase, acetate kinase, succinyl-CoA synthetase, phosphotransacetylase in acetate formation) and is the sole energy source of many fermenters and parasites [ESTABLISHED]. Energy yield accounting: aerobic glucose oxidation yields ~30–32 ATP via glycolysis+TCA+ETC; anaerobic fermentation yields 2–4 ATP per glucose; acetate production via PTA–ACK adds 1 ATP [ESTABLISHED]. These stoichiometries underpin flux-balance models (see Part XXV systems biology, Division 25) [ESTABLISHED].

## 4. Autotrophic Carbon Fixation

Six known CO₂ fixation pathways operate in microbes: (i) **Calvin–Benson–Bassham (CBB)** — RuBisCO fixes CO₂ to 3-PGA, reduced via phosphoglycerate kinase/glyceraldehyde-3-P dehydrogenase using NADPH; found in cyanobacteria (*Synechocystis* PCC 6803), purple bacteria, algae, plants [ESTABLISHED]; (ii) **reductive TCA (rTCA)** — ferredoxin-dependent reverse TCA in green sulfur bacteria (*Chlorobium*), some archaea, and symbiotic chemoautotrophs [ESTABLISHED]; (iii) **Wood–Ljungdahl (WL)** — CO₂/CO reduced to acetate via CO dehydrogenase/acetyl-CoA synthase in acetogens and methanogens [ESTABLISHED]; (iv) **3-hydroxypropionate (3-HP) and 3-HP/4-HP dicarboxylate cycles** — in *Chloroflexus* and some archaea [ESTABLISHED]; (v) **serine cycle** — in *Rhodospirillum rubrum* and some methylotrophs [ESTABLISHED]; (vi) **reductive acetyl-CoA pathway variants** in autotrophic Thaumarchaeota [ESTABLISHED]. Carboxysomes concentrate CO₂ for RuBisCO; Form I vs Form II RuBisCO differ in CO₂/O₂ specificity [ESTABLISHED].

### 4.5 Lipid, amino-acid, and nucleotide metabolism

Fatty-acid biosynthesis (type II FAS in bacteria: FabH/FabI/FabZ/FabG/FabF; type I megasynthases in fungi) produces membrane lipids; isoprenoid biosynthesis via the MEP (non-mevalonate) pathway in bacteria/cyanobacteria/plants or the mevalonate pathway in archaea/fungi supplies hopanoids, carotenoids, and prenyl groups [ESTABLISHED]. Hopanoids (bacterial sterol surrogates) are produced by many Gram-negatives via squalene-hopene cyclase; sterols are rare in bacteria but essential in some (e.g., *Mycoplasma* requires cholesterol uptake) [ESTABLISHED]. Amino-acid biosynthesis follows conserved pathways (e.g., the *trp*, *his*, *leu*, *ilv*, *phe* operons in *E. coli*) with feedback inhibition; Many pathogens are auxotrophic for specific nutrients: *Haemophilus influenzae* requires exogenous NAD⁺ (factor V) and hemin (factor X); *Neisseria* spp. require cysteine/cystine and arginine; *Mycoplasma* spp. lack cell walls and have minimal biosynthetic capacity, importing amino acids, nucleotides, and sterols from hosts [ESTABLISHED]. Nucleotide metabolism includes salvage vs de novo purine/pyrimidine pathways; many intracellular pathogens (*Chlamydia*, *Rickettsia*, *Mycoplasma*) have lost de novo synthesis and rely on host nucleotides [ESTABLISHED].

### 4.6 Photosynthesis and rhodopsin-based energy conservation

Oxygenic photosynthesis (photosystems I+II, water as electron donor) operates in cyanobacteria (*Synechocystis* PCC 6803, *Prochlorococcus* MED4) and microalgae; anoxygenic photosynthesis uses bacteriochlorophyll with single reaction centers and alternative donors (H₂S, Fe²⁺, H₂) in purple bacteria (*Rhodobacter*, *Rhodopseudomonas*) and green sulfur bacteria (*Chlorobium*) [ESTABLISHED]. Photoheterotrophs generate ATP without fixing CO₂ [ESTABLISHED]. Microbial rhodopsins (bacteriorhodopsin in *Halobacterium salinarum*, proteorhodopsins in marine bacteria, xanthorhodopsins) pump protons using retinal, enabling light-driven energy conservation without chlorophyll—one of the most widespread microbial energy-harvesting systems [ESTABLISHED]. Photoactive yellow protein and cryptochromes mediate phototaxis [ESTABLISHED].

## 5. Inorganic and One-Carbon Metabolism

### 5.1 Nitrogen metabolism

Nitrogen fixation (N₂ → NH₃) is catalyzed by nitrogenase (MoFe protein, genes *nifHDK*), an O₂-sensitive enzyme requiring ~16 ATP per N₂; found in *Rhizobium*–legume symbioses, free-living *Azotobacter vinelandii* (which produces O₂-tolerant nitrogenase), cyanobacteria (*Anabaena*, heterocysts), and some archaea [ESTABLISHED]. Assimilatory nitrate reduction (Nas/Nar) converts NO₃⁻ to NH₄⁺ for biosynthesis; dissimilatory nitrate reduction to ammonium (DNRA) and denitrification (NO₃⁻→NO₂⁻→NO→N₂O→N₂) are anaerobic respiratory pathways; nitrification oxidizes NH₄⁺→NO₂⁻ (ammonia monooxygenase, *amoA*) and NO₂⁻→NO₃⁻ (nitrite oxidoreductase, *nxrA*) in bacteria and archaea (Thaumarchaeota) [ESTABLISHED]. Anammox (anaerobic ammonium oxidation: NH₄⁺ + NO₂⁻ → N₂) occurs in Planctomycetes (*Kuenenia stuttgartiensis*) within the anammoxosome compartment [ESTABLISHED].

### 5.2 Sulfur, iron, and other chemolithotrophic pathways

Sulfur oxidation: sulfide, thiosulfate, elemental sulfur, and sulfite are oxidized to sulfate by *Thiobacillus*, *Sulfolobus*, *Acidithiobacillus* (e.g., *A. ferrooxidans* oxidizing Fe²⁺ and sulfide), and marine symbionts; reverse pathways include dissimilatory sulfate reduction (DSR) to H₂S in *Desulfovibrio* and sulfur reduction [ESTABLISHED]. Iron oxidation (Fe²⁺→Fe³⁺) supports *Gallionella*, *Leptothrix*, and acidophiles; manganese oxidation (*Pseudomonas putida* GTA14-like strains) and arsenic redox (*Alcaligenes*, *Shewanella*) complete the metal-redox repertoire [ESTABLISHED]. Chemolithoautotrophs fix CO₂ via CBB or rTCA while oxidizing these substrates [ESTABLISHED].

### 5.3 Phosphorus, iron, and other assimilatory pathways

Inorganic phosphate (Pi) is imported by Pit (low-affinity) and Pst (high-affinity ABC) systems and incorporated via PhoA alkaline phosphatase and the Pho regulon (*phoA*, *phoBR*, *phoU*) under phosphate starvation [ESTABLISHED]. Sulfate assimilation proceeds through APS/PAPS to sulfide for cysteine/methionine biosynthesis (CysH/CysI/CysJ sulfate reductase); alternative sulfur sources include thiosulfate and organosulfur [ESTABLISHED]. Iron is acquired via siderophores (enterobactin in *E. coli*, pyoverdine in *P. aeruginosa*, mycobactins in *M. tuberculosis*) and ABC transporters; heme uptake and ferritin storage provide additional routes [ESTABLISHED]. Vitamin B12 (cobalamin) biosynthesis is a complex anaerobic pathway confined to some bacteria/archaea; many microbes are B12 auxotrophs requiring it for methionine synthase and methylmalonyl-CoA mutase [ESTABLISHED].

### 5.4 Methanogenesis and methylotrophy

Methanogenesis is the terminal step of anaerobic digestion: hydrogenotrophic (4H₂+CO₂→CH₄), acetoclastic (acetate→CH₄+CO₂), and methylotrophic methanogenesis are catalyzed by the Wood–Ljungdahl pathway plus methyl-coenzyme M reductase (*mcrABG*); the pathway is strictly anaerobic and confined to Euryarchaeota (*Methanobacterium*, *Methanosarcina*) [ESTABLISHED]. Methylotrophy (growth on C1 compounds: methane, methanol, methylamine) uses formaldehyde as central intermediate; methane oxidation (methanotrophy) is performed by Gammaproteobacteria (*Methylococcus*, *Methylomicrobium*) and Verrucomicrobiota (*Methylacidiphilum*), using particulate or soluble methane monooxygenase (pMMO/sMMO) [ESTABLISHED]. These pathways drive the global methane cycle and are exploited in wastewater biogas and single-cell protein production [ESTABLISHED].

## 6. Specialized and Secondary Metabolism

### 6.1 Secondary metabolism and natural products

Secondary metabolites are nonessential compounds (antibiotics, siderophores, pigments, surfactants, toxins) synthesized by modular enzyme systems: nonribosomal peptide synthetases (NRPS) and polyketide synthases (PKS) in *Streptomyces coelicolor* A3(2) and *Bacillus subtilis* produce antibiotics and surfactins; ribosomally synthesized and post-translationally modified peptides (RiPPs, e.g., lanthipeptides, thiopeptides) are encoded by precursor + modification enzyme gene clusters [ESTABLISHED]. Genome mining (antiSMASH) identifies cryptic clusters; ~70% of bacterial secondary-metabolite clusters are silent under laboratory conditions [ESTABLISHED].

### 6.3 Xenobiotic degradation and bioremediation metabolism

Many environmental bacteria catabolize pollutants as carbon/energy sources: toluene/xylene degradation via the TOL plasmid (*Pseudomonas putida* mt-2, *xyl* genes encoding toluene dioxygenase and meta-cleavage pathway), naphthalene via NAH plasmid (*P. putida* G7), PCB degradation by *Burkholderia* and *Dehalococcoides* (reductive dechlorination of organohalides), and herbicide/pesticide degradation (atrazine by *Pseudomonas* ADP, 2,4-D by *Cupriavidus*). These pathways supply the bioremediation cases in Part XXXIII (Division 50) and environmental engineering (Division 49) [ESTABLISHED].

### 6.4 Extremophile metabolic adaptations

Extremophile metabolism reflects physicochemical constraints: acidophiles (*Acidithiobacillus*, *Ferroplasma*, *Sulfolobus*) maintain internal pH near neutrality via reversed membrane potential (positive-inside Δψ) and specialized membrane lipids; halophiles (*Halobacterium*, *Haloferax*) accumulate K⁺ and accumulate/compatible solutes (ectoine, hydroxyectoine, trehalose) for osmotic balance; psychrophiles (*Psychrobacter*, *Colwellia*) produce antifreeze proteins and polyunsaturated fatty acids to maintain membrane fluidity; piezophiles (*Shewanella benthica*, *Moritella*) adjust membrane lipid composition and use pressure-stable enzymes; thermophiles (*Thermus aquaticus*—source of Taq polymerase, *Sulfolobus*, *Pyrococcus*) have thermostable proteins with increased ionic interactions and compact hydrophobic cores [ESTABLISHED]. These adaptations are covered in Part XXVI Division 61 [ESTABLISHED].

### 6.5 Host-microbe co-metabolism

The human gut microbiome encodes metabolic capacity absent from the host: degradation of complex polysaccharides (glycan utilization loci in *Bacteroides thetaiotaomicron*), bile-acid transformations (7α-dehydroxylation producing secondary bile acids), trimethylamine production from choline/carnitine (linked to cardiovascular risk via TMAO), short-chain fatty acid production (acetate, propionate, butyrate), vitamin K and B-vitamin synthesis, and urolithin/indole production from dietary precursors [ESTABLISHED]. These pathways are covered in Part XIV (human microbiome) and Part XVI biogeochemical cycles [ESTABLISHED].

## 7. Database Identifiers and Crosswalk

Pathway records map onto KEGG (map numbers and ortholog K-IDs), MetaCyc (pathway and reaction IDs), BRENDA (enzyme kinetic entries), ExplorEnz/ENZYME (EC numbers), and organism-specific databases (EcoCyc for *E. coli*, MetaCyc for broad coverage, BioCyc for hundreds of organisms, KEGG for global maps) [ESTABLISHED]. Metabolites carry HMDB (Human Metabolome Database) and ChEBI identifiers; enzymes carry UniProt accessions; reactions carry RHEA identifiers [ESTABLISHED]. The knowledge graph links Pathway→Enzyme→Metabolite entities to these identifiers [ESTABLISHED].

### 7.5 Quantitative metabolism: yields, stoichiometry, and thermodynamics

Metabolic accounting uses standard free-energy changes (ΔG′°) to predict pathway direction and feasibility: aerobic glucose oxidation releases roughly −2,840 kJ/mol with theoretical yield ~30–32 ATP; fermentation yields far less because NAD⁺ regeneration relies on substrate-level phosphorylation only [ESTABLISHED]. Flux-balance analysis (FBA) uses stoichiometric matrices (BiGG Models identifiers: iJO1366 for *E. coli* K-12, iMM904 for *S. cerevisiae*) to predict growth rates and gene essentiality under nutrient constraints [ESTABLISHED]. Thermodynamic constraints and 13C metabolic flux analysis (13C-MFA) refine these predictions experimentally [ESTABLISHED]. These quantitative frameworks connect pathway records to systems-biology modeling (Part XI Division 25) and industrial fermentation design (Part XX Division 45) [ESTABLISHED].

### 7.6 Omics-level crosswalks

Pathway records integrate with multi-omics: metagenomic pathway reconstruction (e.g., HUMAnN3 for human microbiome), transcriptomic pathway enrichment (KEGG enrichment analyses), proteomic quantification of enzyme abundance, and metabolomic profiling (GC-MS/LC-MS metabolite identification via HMDB/METLIN) [ESTABLISHED]. The knowledge graph links Pathway→Enzyme→Metabolite→Organism entities to KEGG/MetaCyc/BRENDA identifiers, enabling cross-database queries [ESTABLISHED].

## 8. Extended Pathway and Energetic Records

The records below catalog additional named pathways, pathway variants, and energetics not detailed above, each with representative organisms and database-anchored identifiers [ESTABLISHED].

### 8.1 Glycolytic variants across domains

- **Semi-phosphorylative Entner–Doudoroff**: the crenarchaeal ED variant (found in *Sulfolobus* spp.) phosphorylates glucose to glucose-1-phosphate (rather than glucose-6-phosphate) and proceeds through gluconate; it conserves one ATP and is distinct from the bacterial ED pathway, which skips PFK entirely [ESTABLISHED].
- **Non-phosphorylative Entner–Doudoroff**: in hyperthermophilic archaea (*Thermoproteus*, some *Pyrococcus*), glucose is oxidized to gluconate then 2-keto-3-deoxygluconate (KDG) without ATP investment, yielding pyruvate and glyceraldehyde-3-P; the variant reflects the loss of hexokinase in lineages where sugar phosphorylation is absent [ESTABLISHED].
- **Modified EMP in apicomplexans and protists**: *Plasmodium* blood stages import glucose via a hexose transporter (PfHT1, a drug target of compounds like 4-aminoquinolines' off-target activity) and ferment it to lactate; *Giardia* and *Trichomonas* lack mitochondria entirely and rely on substrate-level phosphorylation plus arginine dihydrolase for ATP [ESTABLISHED].

### 8.2 Carbon-fixation enzyme and pathway variants

- **RuBisCO forms and kinetics**: Form I RuBisCO (L₈S₈) dominates cyanobacteria and plants; Form II (L₂) occurs in some proteobacteria and algae; Forms III/IV are archaeal; CO₂/O₂ specificity varies ~100-fold among forms, with Form I in carboxysomes concentrating CO₂ to suppress photorespiration [ESTABLISHED].
- **Reductive acetyl-CoA (Wood–Ljungdahl) details**: the pathway uses CO dehydrogenase/acetyl-CoA synthase (CODH/ACS complex) to reduce CO₂/CO to a methyl group (via methyltetrahydrofolate) and a carbonyl group (via CO) that condense to acetyl-CoA; it operates in acetogens (*Clostridium ljungdahlii*, *Moorella thermoacetica*) and methanogens, and some autotrophic Thaumarchaeota fix CO₂ via a related pathway [ESTABLISHED].
- **Hydroxypropionate cycles**: the 3-hydroxypropionate (3-HP) cycle operates in *Chloroflexus aurantiacus* (green nonsulfur bacteria) and some archaea; the 3-HP/4-hydroxybutyrate dicarboxylate cycle occurs in *Ignisphaera aggregata* and Thaumarchaeota—both fix 2 CO₂ per turn using different intermediates [ESTABLISHED].
- **Serine cycle**: methylotrophic proteobacteria (*Rhodospirillum rubrum*) and some methylotrophs fix CO₂ via serine–glyoxylate regeneration, distinct from the CBB cycle [ESTABLISHED].

### 8.3 Energy conservation variants

- **Sodium-motive force**: *Vibrio* spp. and *Propionigenium modestum* couple Na⁺ gradients to ATP synthesis and motility; *P. modestum* uses a Na⁺-translocating decarboxylase (methylmalonyl-CoA decarboxylase) to pump Na⁺—an alternative bioenergetic currency to proton gradients [ESTABLISHED].
- **Electron bifurcation**: flavin-based electron bifurcation (Etf/Fld systems) couples exergonic and endergonic redox reactions, producing low-potential ferredoxin needed for CO₂ fixation and nitrogen fixation; the mechanism was elucidated in *Acetobacterium woodii* and is widespread in anaerobes [ESTABLISHED].
- **Ectosymbiotic and extracellular electron transfer**: dissimilatory metal-reducing bacteria (*Geobacter sulfurreducens*, *Shewanella oneidensis* MR-1) transfer electrons to insoluble Fe(III)/Mn(IV) oxides via outer-membrane cytochromes (OmcB/OmcS in *Geobacter*, MtrCAB porin–cytochrome complex in *Shewanella*), enabling respiration on solid-phase acceptors and supporting microbial fuel cells [ESTABLISHED].
- **Anoxygenic photophosphorylation**: cyclic electron flow around reaction centers generates ATP without NADPH (or with reversed electron flow for NADPH); bacteriochlorophyll-based systems in purple bacteria (*Rhodobacter sphaeroides*) and green sulfur bacteria (*Chlorobium tepidum*) fix CO₂ via rTCA or Calvin cycle variants [ESTABLISHED].

### 8.4 Nitrogen and sulfur pathway details

- **DNRA vs denitrification**: dissimilatory nitrate reduction to ammonium (DNRA) reduces NO₃⁻ to NH₄⁺ via the periplasmic cytochrome *c* nitrite reductase *nrfA* in *Escherichia coli* and *Shewanella*; denitrification proceeds NO₃⁻→NO₂⁻→NO→N₂O→N₂ via *nar/nirK/nos/nor* genes in *Pseudomonas* and *Paracoccus*; the two pathways partition nitrogen differently in sediments and gut [ESTABLISHED].
- **Sulfur oxidation systems**: the Sox complex (*soxXYZAB*) in *Thiobacillus* and relatives oxidizes thiosulfate to sulfate in the periplasm; reverse dissimilatory sulfite reductase (rDSR) in *Desulfovibrio* runs the DSR pathway in reverse for sulfide oxidation; *Acidithiobacillus ferrooxidans* couples Fe²⁺/S⁰ oxidation to sulfuric acid production at pH <1.5 [ESTABLISHED].
- **Anammox stoichiometry and compartmentalization**: the anammox reaction NH₄⁺ + NO₂⁻ → N₂ + 2H₂O releases ~ΔG sufficient for carbon fixation via the Wood–Ljungdahl pathway; *Kuenenia stuttgartiensis* localizes hydrazine oxidation to the anammoxosome, an intracytoplasmic membrane compartment—an unusual bacterial organelle [ESTABLISHED].
- **Nitrogenase variants**: the MoFe nitrogenase (*nifHDK*) is most common; alternative VFe and FeFe nitrogenases (*anf*/*vnf* genes) function under Mo limitation or anaerobiosis in some diazotrophs, expanding the nitrogen-fixation niche [ESTABLISHED].

### 8.5 Specialized fermentations and secondary pathways

- **Succinate and organic-acid production**: *Actinobacillus succinogenes* and engineered *E. coli* produce succinate via the reductive TCA branch (PEP carboxylase + malate dehydrogenase + fumarate reductase); it is a platform chemical for bio-based plastics [ESTABLISHED].
- **Acrylate pathway**: *Clostridium propionicum* ferments lactate to propionate via acrylyl-CoA intermediates; the pathway is an alternative to the randomizing (methylmalonyl-CoA) and non-randomizing (acrylate) propionate routes in different bacteria [ESTABLISHED].
- **Solventogenesis regulation**: *Clostridium acetobutylicum* solventogenesis is controlled by Spo0A, σᴴ, and acid end-products (acetate/butyrate trigger solvent switch); engineered strains (e.g., 824, M5) produce butanol-dominant broths for biofuel applications [ESTABLISHED].
- **Methylotrophic RuMP and XMM pathways**: methanotrophs and methylotrophs oxidize C1 compounds via methane monooxygenase (pMMO/sMMO) → methanol → formaldehyde; formaldehyde is assimilated via the ribulose monophosphate (RuMP) cycle or the xylulose monophosphate (XuMP) cycle, with NADH/NADPH balancing determining growth yield [ESTABLISHED].
- **Methanogen substrate diversity**: beyond hydrogenotrophic and acetoclastic methanogenesis, methylotrophic methanogens (*Methanosarcina*) demethylate methanol, methylamines, and dimethyl sulfide via methyl-CoM reductase (*mcrABG*) and corrinoid-dependent methyltransferases [ESTABLISHED].

### 8.6 Pathway database identifier crosswalk

KEGG map numbers anchor pathway claims: map00010 (glycolysis/gluconeogenesis), map00020 (TCA cycle), map00190 (photosynthesis), map00195 (photosynthesis antenna), map00620 (pyruvate metabolism), map00630 (glyoxylate cycle), map00710 (carbon fixation in photosynthetic organisms), map00680 (methane metabolism), map00910 (nitrogen metabolism), map00920 (sulfur metabolism), map00970 (aminoacyl-tRNA biosynthesis) [ESTABLISHED]. MetaCyc pathway identifiers (e.g., PWY-5484 for EMP glycolysis, GLYCOLYSIS variants, TCA-CYCLE-GLYOXYLATE-BYPASS, RUBISCO-CALVIN-CYCLE-PWY, METHANOGENESIS variants) and BRENDA EC entries provide enzyme-level cross-references; the corpus links pathway claims to both KEGG and MetaCyc so that readers can verify stoichiometry and organism distribution [ESTABLISHED].

### 8.7 Additional central-metabolism and photosynthesis details

- **Acetate metabolism**: acetate is produced via phosphotransacetylase–acetate kinase (PTA–ACK) or pyruvate formate lyase (PFL) in *E. coli*; acetate uptake uses acetyl-CoA synthetase (ACS) or the Pta–AckA reverse pathway; acetate overflow is a hallmark of fast-growing *E. coli* and a regulator of biofilm formation (acetate→acetyl-P→c-di-GMP signaling) [ESTABLISHED].
- **Glyoxylate shunt**: isocitrate lyase (*aceA*) and malate synthase (*aceB*) bypass the decarboxylation steps of the TCA cycle, enabling growth on acetate/fatty acids; essential for *M. tuberculosis* persistence and plant-pathogen virulence (e.g., *Pseudomonas syringae* uses glyoxylate cycle during infection) [ESTABLISHED].
- **Methylcitrate cycle**: propionate is metabolized via 2-methylcitrate in many bacteria; *E. coli* and *M. tuberculosis* use prp genes; the cycle is essential for growth on odd-chain fatty acids and is a drug target in mycobacteria [ESTABLISHED].
- **Photosystem II oxygen-evolving complex**: PSII contains a Mn₄CaO₅ cluster that oxidizes water to O₂; electrons flow through pheophytin, plastoquinone, cytochrome b₆f, plastocyanin to PSI (P700), then ferredoxin/NADP⁺ reductase; cyclic electron flow around PSI generates ATP without NADPH [ESTABLISHED].
- **Anoxygenic reaction centers**: purple bacteria (*Rhodobacter*) use a single L/M reaction-center heterodimer with bacteriochlorophyll; green sulfur bacteria (*Chlorobium*) use FeS-type reaction centers and chlorosomes (light-harvesting antennae)—distinct from oxygenic PSI/PSII [ESTABLISHED].
- **Bacteriorhodopsin photocycle**: light-driven proton pumping via all-trans→13-cis retinal isomerization proceeds through K, L, M, N, O intermediates; the M state is the primary proton-release step; proteorhodopsins in marine bacteria use green vs blue light absorption tuned by two amino acids—one of the most widespread microbial energy-harvesting systems [ESTABLISHED].
- **Chemolithotrophic energetics**: iron oxidizers (*Gallionella*, *Leptothrix*) and sulfur oxidizers (*Thiobacillus*) often incompletely oxidize substrates to save energy; mixotrophy (simultaneous chemo- and photo-/heterotrophy) is common in oligotrophic environments [ESTABLISHED].

## 9. Synthesis

Metabolic pathways are the operational core of microbial physiology: they explain energy budgets, nutrient niches, biogeochemical fluxes, and drug targets. The encyclopedia layer records them as named, identifier-anchored entities spanning the universal central metabolism (glycolysis, TCA, ETC, ATP synthase) through the specialized extremophile and symbiotic pathways (methanogenesis, anammox, nitrogen fixation, secondary metabolism). Together with structures (Chapter 123) and genes (Chapter 124), these records complete the molecular vocabulary of the corpus.

## Cross-References

- Chapter 121 (Organism Profiles Encyclopedia; MMC-27-121)
- Chapter 123 (Structures and Components Encyclopedia; MMC-27-123)
- Chapter 124 (Genes and Molecular Systems Encyclopedia; MMC-27-124)
- Microbial nutrition and energy metabolism (Part X, Division 21); biochemical pathways (Part X, Division 22); biogeochemistry (Part XII, Division 27); human microbiome metabolism (Part XIV, Division 30)

## References / Further Reading

- Berg, Tymoczko & Stryer, *Biochemistry* (pathway chapters); Lehninger *Principles of Biochemistry*.
- KEGG: Kanehisa, M., et al. KEGG for integration of genomic and molecular biology data. *Nucleic Acids Research* (annual updates).
- MetaCyc: Caspi, R., et al. MetaCyc and the MetaCyc collection of pathway databases. *Nucleic Acids Research*.
- BRENDA enzyme database (brenda-enzymes.org); ENZYME/ExplorEnz (expasy.org).
- Madigan, Martinko, Parker, *Brock Biology of Microorganisms* (metabolic diversity chapters).
- Thauer, R. K., et al. (2008). An overview on acetate metabolism. *Biochimica et Biophysica Acta* 1784:843–852.
- Burgess, J. G., et al. on nitrogen fixation energetics; Postgate, J. *Nitrogen Fixation* (Cambridge).
