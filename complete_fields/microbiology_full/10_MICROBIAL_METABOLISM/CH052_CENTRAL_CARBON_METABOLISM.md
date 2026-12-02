---
domain_id: MMC-10-052
title: Central Carbon Metabolism in Microbes — Glycolysis, Pentose Phosphate, Entner–Doudoroff, TCA Cycle, and Glyoxylate Shunt
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p9-11
keywords: [glycolysis, Embden-Meyerhof, Entner-Doudoroff, pentose phosphate pathway, TCA cycle, citric acid cycle, glyoxylate cycle, gluconeogenesis, phosphoenolpyruvate, pyruvate, acetyl-CoA, NADH, carbon metabolism, anaplerosis]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/10_MICROBIAL_METABOLISM/CH052_CENTRAL_CARBON_METABOLISM.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Central Carbon Metabolism in Microbes — Glycolysis, Pentose Phosphate, Entner–Doudoroff, TCA Cycle, and Glyoxylate Shunt

## Abstract

Central carbon metabolism is the core network that converts diverse carbon substrates into the precursors for biosynthesis, generates reducing power (NADH, NADPH, FADH₂) for energy conservation, and produces the metabolic intermediates that feed all other pathways. This chapter describes the major routes of glucose and carbon catabolism in microbes: the Embden–Meyerhof–Parnas (EMP) glycolysis of most bacteria and eukaryotes; the Entner–Doudoroff (ED) pathway characteristic of many Gram-negative bacteria; the pentose phosphate pathway (PPP) providing NADPH and pentoses; the pyruvate dehydrogenase complex and tricarboxylic acid (TCA) cycle oxidizing acetyl-CoA; the glyoxylate cycle enabling growth on acetate and C₂ compounds; and gluconeogenesis synthesizing glucose from non-carbohydrate precursors. Pathway stoichiometry, regulation, and the metabolic logic of flux distribution are emphasized. [ESTABLISHED]

## Keywords

Glycolysis; Embden-Meyerhof-Parnas; Entner-Doudoroff; pentose phosphate pathway; TCA cycle; citric acid cycle; glyoxylate cycle; gluconeogenesis; pyruvate; acetyl-CoA; NADH; NADPH; phosphoenolpyruvate; anaplerosis; carbon metabolism; fermentation products.

## 1. Overview: The Central Metabolic Network

Central carbon metabolism is the intersection of catabolism and anabolism [ESTABLISHED]. Catabolism breaks down carbohydrates, amino acids, and fatty acids into a small set of central intermediates — pyruvate, acetyl-CoA, and TCA cycle intermediates — that feed biosynthesis. Anabolism synthesizes cell components from these same intermediates. The network is highly conserved but shows remarkable variation: different organisms use different glycolytic pathways, have incomplete or modified TCA cycles, and possess alternative routes for key reactions [ESTABLISHED].

The key design principles are [ESTABLISHED]:

- **A small set of central metabolites** — glucose-6-phosphate, fructose-1,6-bisphosphate, glyceraldehyde-3-phosphate, 3-phosphoglycerate, phosphoenolpyruvate (PEP), pyruvate, acetyl-CoA, citrate, α-ketoglutarate, oxaloacetate — serve as hubs connecting hundreds of pathways.
- **Reducing power is as important as ATP** — NADH feeds the ETC for energy; NADPH feeds biosynthesis (fatty acid, nucleotide, amino acid synthesis); the balance between them is critical.
- **Pathways are regulated at key irreversible steps** — phosphofructokinase (PFK), pyruvate kinase, pyruvate dehydrogenase, isocitrate dehydrogenase, and α-ketoglutarate dehydrogenase are major control points.
- **Compartmentalization** in eukaryotes (glycolysis in cytoplasm, TCA in mitochondria) requires transport systems and creates distinct redox pools [ESTABLISHED].

## 2. Embden–Meyerhof–Parnas Glycolysis

The EMP pathway is the most common glycolytic route, converting glucose to pyruvate with a net gain of 2 ATP and 2 NADH [ESTABLISHED]:

**Investment phase (ATP consumed):**
1. Glucose → glucose-6-phosphate (hexokinase/glucokinase; ATP → ADP) [ESTABLISHED]
2. G6P → fructose-6-phosphate (phosphoglucose isomerase) [ESTABLISHED]
3. F6P → fructose-1,6-bisphosphate (phosphofructokinase-1, PFK-1; ATP → ADP) — **key regulatory step** [ESTABLISHED]

**Cleavage:**
4. FBP → dihydroxyacetone phosphate (DHAP) + glyceraldehyde-3-phosphate (aldolase) [ESTABLISHED]
5. DHAP → G3P (triose phosphate isomerase) [ESTABLISHED]

**Payoff phase (ATP/NADH generated):**
6. G3P → 1,3-bisphosphoglycerate (glyceraldehyde-3-phosphate dehydrogenase; NAD⁺ → NADH + Pi) [ESTABLISHED]
7. 1,3-BPG → 3-phosphoglycerate (phosphoglycerate kinase; ATP generated — substrate-level phosphorylation) [ESTABLISHED]
8. 3-PG → 2-PG → PEP (phosphoglycerate mutase, enolase; loses H₂O) [ESTABLISHED]
9. PEP → pyruvate (pyruvate kinase; ATP generated — substrate-level phosphorylation; PEP's high-energy phosphate bond yields more ATP than the investment) [ESTABLISHED]

**Net stoichiometry:** Glucose + 2 ADP + 2 Pi + 2 NAD⁺ → 2 pyruvate + 2 ATP + 2 NADH + 2 H₂O + 2 H⁺ [ESTABLISHED]. Under aerobic conditions, pyruvate enters the TCA cycle; under anaerobic conditions, it is reduced to lactate, ethanol, or other fermentation products to regenerate NAD⁺ [ESTABLISHED].

**Regulation:** PFK-1 is the main control point — inhibited by ATP and citrate, activated by AMP, ADP, and fructose-2,6-bisphosphate (F2,6BP, synthesized by PFK-2); pyruvate kinase is inhibited by ATP and activated by FBP (feed-forward) [ESTABLISHED]. In *E. coli*, the phosphotransferase system (PTS) imports glucose and phosphorylates it during transport, coupling uptake to metabolism [ESTABLISHED].

## 3. Entner–Doudoroff Pathway

The ED pathway is an alternative to EMP glycolysis used by many Gram-negative bacteria (e.g., *Pseudomonas*, *Azotobacter*, *Zymomonas*) and some Gram-positives [ESTABLISHED]. It bypasses the PFK step and produces pyruvate plus glyceraldehyde-3-phosphate:

1. Glucose-6-phosphate → 6-phosphogluconate (glucose-6-phosphate dehydrogenase; NADP⁺ → NADPH) [ESTABLISHED]
2. 6-PG → 2-keto-3-deoxy-6-phosphogluconate (6-phosphogluconate dehydratase) [ESTABLISHED]
3. KDPG → glyceraldehyde-3-phosphate + pyruvate (KDPG aldolase) [ESTABLISHED]

**Net stoichiometry:** Glucose + ATP + 2 NADP⁺ + ADP → 2 pyruvate + ATP + NADPH + NADH + H₂O [ESTABLISHED]. The ED pathway yields only 1 ATP net (vs 2 for EMP) but produces NADPH directly — useful for organisms that need reducing power for biosynthesis or for organisms in environments where EMP enzymes are absent [ESTABLISHED]. *Zymomonas mobilis* uses ED exclusively and is remarkable for its very high glycolytic flux (used industrially for ethanol production) [ESTABLISHED].

## 4. Pentose Phosphate Pathway

The PPP (also called hexose monophosphate shunt or phosphogluconate pathway) serves two functions: generate NADPH for reductive biosynthesis and generate pentose-5-phosphates for nucleotide and amino acid synthesis [ESTABLISHED]. It operates in two phases:

**Oxidative phase:**
1. G6P → 6-phosphogluconate (G6PDH; NADP⁺ → NADPH) [ESTABLISHED]
2. 6-PG → ribulose-5-phosphate + CO₂ (6-phosphogluconate dehydrogenase; NADP⁺ → NADPH) [ESTABLISHED]

**Non-oxidative phase:** ribulose-5-P is rearranged by transketolase and transaldolase into ribose-5-P, erythrose-4-P, sedoheptulose-7-P, and fructose-6-P/G3P, which re-enter glycolysis [ESTABLISHED].

The PPP is especially active in organisms requiring NADPH — for fatty acid synthesis, nitrogen fixation (ferredoxin reduction), and detoxification of reactive oxygen species [ESTABLISHED]. In many bacteria the PPP is the primary source of NADPH; in *E. coli*, transhydrogenase (PntAB or UdhA) can convert NADH to NADPH when needed [ESTABLISHED].

## 5. Pyruvate Dehydrogenase and the TCA Cycle

### 5.1 Pyruvate dehydrogenase complex (PDH)

Pyruvate is oxidatively decarboxylated to acetyl-CoA by the **pyruvate dehydrogenase complex** — a massive multi-enzyme assembly (E1 pyruvate dehydrogenase, E2 dihydrolipoyl transacetylase, E3 dihydrolipoyl dehydrogenase) that produces acetyl-CoA + CO₂ + NADH [ESTABLISHED]. PDH is inhibited by phosphorylation (PDH kinase) when ATP/acetyl-CoA/NADH are high, and activated by pyruvate and insulin in eukaryotes [ESTABLISHED]. Some bacteria use **pyruvate:ferredoxin oxidoreductase (PFOR)** or **pyruvate formate-lyase (PFL)** instead — PFL produces formate + acetyl-CoA under anaerobic conditions and is oxygen-labile [ESTABLISHED].

### 5.2 The TCA cycle (Krebs cycle)

The TCA cycle oxidizes acetyl-CoA to 2 CO₂, generating NADH, FADH₂, and GTP/ATP [ESTABLISHED]:

1. Acetyl-CoA + oxaloacetate → citrate (citrate synthase) [ESTABLISHED]
2. Citrate → isocitrate (aconitase) [ESTABLISHED]
3. Isocitrate → α-ketoglutarate + CO₂ + NADH (isocitrate dehydrogenase) — **regulatory step** [ESTABLISHED]
4. α-KG → succinyl-CoA + CO₂ + NADH (α-ketoglutarate dehydrogenase) — **regulatory step** [ESTABLISHED]
5. Succinyl-CoA → succinate + GTP/ATP (succinyl-CoA synthetase — substrate-level phosphorylation) [ESTABLISHED]
6. Succinate → fumarate + FADH₂ (succinate dehydrogenase — also Complex II of ETC) [ESTABLISHED]
7. Fumarate → malate (fumarase) [ESTABLISHED]
8. Malate → oxaloacetate + NADH (malate dehydrogenase) [ESTABLISHED]

**Net per acetyl-CoA:** 3 NADH + 1 FADH₂ + 1 GTP + 2 CO₂ [ESTABLISHED]. The cycle is amphibolic — it oxidizes acetyl-CoA and provides precursors for biosynthesis (α-KG for amino acids, oxaloacetate for gluconeogenesis, citrate for fatty acid synthesis via citrate lyase/ATP-citrate lyase) [ESTABLISHED].

**Incomplete TCA cycles** are common: many bacteria lack α-ketoglutarate dehydrogenase and use the reductive branch only for biosynthesis; some use the glyoxylate cycle instead; some have branched TCA cycles for specific purposes [ESTABLISHED]. In *E. coli*, the TCA cycle is fully oxidative aerobically but becomes incomplete under anaerobic conditions, with glyoxylate cycle and anaplerotic reactions compensating [ESTABLISHED].

## 6. Glyoxylate Cycle

The glyoxylate cycle is a modified TCA cycle that allows growth on C₂ compounds (acetate, acetate derivatives) by bypassing the CO₂-producing steps [ESTABLISHED]. It uses two additional enzymes:

- **Isocitrate lyase:** cleaves isocitrate → succinate + glyoxylate [ESTABLISHED]
- **Malate synthase:** condenses glyoxylate + acetyl-CoA → malate [ESTABLISHED]

Net: 2 acetyl-CoA + 2 NAD⁺ + FAD → succinate + malate + 2 NADH + FADH₂ [ESTABLISHED]. The cycle conserves carbon — two acetyl-CoA (4 carbons) yield one succinate (4 carbons) — enabling net synthesis of glucose from acetate via gluconeogenesis [ESTABLISHED]. It is essential for growth on acetate in bacteria, fungi, and plants; its absence explains why many bacteria cannot grow on acetate alone [ESTABLISHED].

## 7. Gluconeogenesis and Anaplerosis

**Gluconeogenesis** synthesizes glucose from non-carbohydrate precursors (pyruvate, lactate, glycerol, amino acids) by reversing glycolysis [ESTABLISHED]. It uses the same enzymes as glycolysis except at three irreversible steps, which are bypassed by different enzymes: **pyruvate carboxylase + PEP carboxykinase** (instead of pyruvate kinase), **fructose-1,6-bisphosphatase** (instead of PFK), and **glucose-6-phosphatase** (instead of hexokinase) [ESTABLISHED]. These bypasses are energetically expensive but essential for maintaining blood glucose in animals and for growth on non-sugar substrates in microbes [ESTABLISHED].

**Anaplerotic reactions** replenish TCA cycle intermediates: pyruvate carboxylase (pyruvate → oxaloacetate), PEP carboxylase (PEP → oxaloacetate), malic enzyme (malate → pyruvate + CO₂), and glyoxylate cycle reactions [ESTABLISHED]. Anaplerosis is critical when cells drain TCA intermediates for biosynthesis or when growing on substrates that bypass early glycolysis [ESTABLISHED].

## 8. Metabolic Engineering and Flux Analysis

Central carbon metabolism is the primary target of metabolic engineering — the directed modification of pathways to overproduce desired compounds [ESTABLISHED]:

- **Ethanol production:** *Saccharomyces cerevisiae* and engineered *Zymomonas* divert pyruvate to ethanol via pyruvate decarboxylase and alcohol dehydrogenase; *E. coli* engineered with PDC/ADH produces ethanol from glucose [ESTABLISHED].
- **Organic acids:** *Corynebacterium glutamicum* produces glutamate and lysine by overexpressing TCA and amino-acid pathways; *Aspergillus* produces citric acid via TCA overflow [ESTABLISHED].
- **Biofuels:** engineered *E. coli* and yeast produce butanol, isoprenoids, fatty acids, and other advanced biofuels by redirecting central carbon flux [ESTABLISHED].
- **Flux balance analysis (FBA):** computational methods predict metabolic flux distributions through central carbon metabolism under different conditions — a foundational tool of systems biology (see CH059) [ESTABLISHED].

The regulation of central carbon metabolism — through allosteric enzymes, covalent modification (e.g., phosphorylation of isocitrate dehydrogenase in bacteria), and transcriptional control (CRP-cAMP, ArcAB, FNR) — determines how cells allocate carbon between energy, biomass, and products [ESTABLISHED].

## 9. Evolutionary Variation and Unusual Pathways

Central metabolism is not universal in detail [ESTABLISHED]:

- **Non-phosphorylated glycolysis:** some archaea and bacteria use variants that bypass ATP-dependent steps (e.g., the Embden-Meyerhof variant in some archaea, the semi-phosphorylative Entner-Doudoroff in halophilic archaea) [ESTABLISHED].
- **Modified TCA cycles:** some bacteria have branched or incomplete TCA cycles; some use the reductive carboxylation of fumarate or malate for CO₂ fixation [ESTABLISHED].
- **Alternative carbon sources:** methylotrophs use the serine cycle or ribulose monophosphate pathway for C₁ compounds; acetogens use the Wood-Ljungdahl pathway; autotrophs use Calvin, rTCA, or other fixation pathways (see CH053/CH054) [ESTABLISHED].
- **Anaerobic central metabolism:** fermentative bacteria produce diverse end products (acetate, butyrate, propionate, lactate, ethanol, formate, succinate) via branching pathways from central intermediates [ESTABLISHED].

## 9. Metabolic Regulation and Control

Central carbon metabolism is tightly regulated to match substrate availability, energy status, and biosynthetic demand [ESTABLISHED]. Regulation occurs at multiple levels:

### 9.1 Allosteric regulation

Key enzymes are regulated by allosteric effectors — metabolites that bind regulatory sites and alter enzyme activity [ESTABLISHED]:

- **Phosphofructokinase-1 (PFK-1):** inhibited by ATP and citrate; activated by AMP, ADP, and fructose-2,6-bisphosphate — the main control point of glycolysis [ESTABLISHED].
- **Pyruvate kinase:** inhibited by ATP; activated by fructose-1,6-bisphosphate (feed-forward activation) [ESTABLISHED].
- **Isocitrate dehydrogenase:** inhibited by ATP and NADH; activated by ADP — controls TCA flux [ESTABLISHED].
- **α-ketoglutarate dehydrogenase:** inhibited by ATP, NADH, and succinyl-CoA; activated by ADP and Ca²⁺ [ESTABLISHED].
- **PEP carboxylase:** activated by FBP; inhibited by aspartate — controls anaplerosis [ESTABLISHED].

### 9.2 Covalent modification

Enzyme activity is modulated by phosphorylation, acetylation, and other modifications [ESTABLISHED]:

- **Pyruvate dehydrogenase (PDH):** phosphorylated by PDH kinase (inactivated) and dephosphorylated by PDH phosphatase (activated); phosphorylation is triggered by high ATP/acetyl-CoA/NADH [ESTABLISHED].
- **Isocitrate dehydrogenase (bacterial):** phosphorylated by AceK (isocitrate lyase kinase/phosphatase) to switch between TCA and glyoxylate cycle [ESTABLISHED].
- **Acetyl-CoA carboxylase:** inactivated by phosphorylation (glucagon/epinephrine in animals) [ESTABLISHED].

### 9.3 Transcriptional control

Central metabolism genes are regulated by global and specific regulators [ESTABLISHED]:

- **CRP-cAMP:** in *E. coli*, low glucose → high cAMP → CRP-cAMP activates genes for alternative carbon sources (lactose, maltose, arabinose) [ESTABLISHED].
- **Catabolite repression:** glucose suppresses genes for secondary substrates via inducer exclusion and CcpA (Gram-positives) [ESTABLISHED].
- **ArcAB:** two-component system senses respiratory redox state and regulates aerobic/anaerobic metabolism [ESTABLISHED].
- **FNR:** oxygen-sensitive transcription factor activates anaerobic genes [ESTABLISHED].
- **Stringent response:** ppGpp reduces rRNA transcription and activates amino-acid biosynthesis during starvation [ESTABLISHED].

## 10. Metabolic Flexibility and Overflow Metabolism

Microbes exhibit remarkable metabolic flexibility — the ability to switch between substrates, pathways, and energy strategies in response to environmental changes [ESTABLISHED]. This flexibility is a key ecological advantage but also creates challenges for prediction and control [ESTABLISHED].

**Overflow metabolism** occurs when cells consume substrate faster than they can process it through central metabolism, leading to accumulation of byproducts [ESTABLISHED]. Examples: *E. coli* produces acetate when glucose uptake exceeds respiratory capacity (the "acetate switch"); yeast produces ethanol under aerobic conditions when glucose is abundant (the Crabtree effect); cancer cells exhibit aerobic glycolysis (Warburg effect) with similar overflow [ESTABLISHED]. Overflow metabolism is a consequence of the trade-off between substrate uptake rate and downstream processing capacity [ESTABLISHED].

**Metabolic switching** is the ability to use different substrates or pathways depending on availability [ESTABLISHED]. *E. coli* can switch between glucose and lactose, between aerobic respiration and fermentation, and between oxidative phosphorylation and substrate-level phosphorylation; *Shewanella* can use dozens of electron acceptors; some bacteria can fix CO₂ or degrade complex polymers depending on conditions [ESTABLISHED].

**Dormancy and persistence** are extreme forms of metabolic flexibility — cells shut down metabolism to survive stress [ESTABLISHED]. Persister cells (see CH048) have minimal metabolic activity and are tolerant to antibiotics; spores and cysts are metabolically dormant [ESTABLISHED].

## 11. Biosynthesis from Central Metabolites

Central carbon metabolism does not end at pyruvate and acetyl-CoA — it feeds biosynthesis of all cellular components [ESTABLISHED]. The central intermediates are precursors for:

- **Amino acids:** α-ketoglutarate → glutamate → glutamine, proline, arginine; oxaloacetate → aspartate → asparagine, methionine, threonine, lysine; pyruvate → alanine, valine, leucine; 3-phosphoglycerate → serine → glycine, cysteine; erythrose-4-P + PEP → aromatic amino acids (phenylalanine, tyrosine, tryptophan) [ESTABLISHED].
- **Nucleotides:** ribose-5-P (from PPP) → PRPP → purines and pyrimidines; also provides ribose for RNA/DNA [ESTABLISHED].
- **Lipids:** acetyl-CoA → fatty acids (via fatty acid synthase); glycerol-3-P + fatty acids → phospholipids; mevalonate or methylerythritol phosphate pathways → isoprenoids/sterols [ESTABLISHED].
- **Cell wall components:** UDP-glucose → peptidoglycan precursors; acetyl-CoA + malonyl-CoA → fatty acids for membranes [ESTABLISHED].
- **Cofactors:** acetyl-CoA → CoA; methionine → SAM; chorismate → menaquinone, folate precursors [ESTABLISHED].

The central metabolites are thus hubs connecting catabolism to anabolism — their availability determines biosynthetic capacity and growth rate [ESTABLISHED]. Pathway engineering targets these hubs to redirect flux toward desired products [ESTABLISHED].

## 12. Metabolic Pathways in Unusual Organisms

Central carbon metabolism varies across microbial groups in ways that reflect ecology and evolution [ESTABLISHED]:

- **Methylotrophs:** use the serine cycle or ribulose monophosphate pathway to assimilate C₁ compounds; lack the CBB cycle [ESTABLISHED].
- **Acetogens:** use the Wood-Ljungdahl pathway to fix CO₂ to acetate; bypass glycolysis entirely [ESTABLISHED].
- **Methanogens:** use modified versions of central metabolism with unique C₁ intermediates (methanofuran, tetrahydromethanopterin) [ESTABLISHED].
- **Sulfur oxidizers:** often have incomplete TCA cycles and use reverse electron transport to generate NADH [ESTABLISHED].
- **Photosynthetic bacteria:** use the Calvin cycle or rTCA for CO₂ fixation; have modified glycolysis [ESTABLISHED].
- **Parasitic bacteria:** many have lost central metabolic genes and rely on host metabolites; *Mycoplasma* lacks glycolysis and TCA entirely [ESTABLISHED].
- **Fungi and algae:** have compartmentalized metabolism — glycolysis in cytoplasm, TCA in mitochondria/chloroplasts — with transport systems linking compartments [ESTABLISHED].

These variations demonstrate that central carbon metabolism is a conserved framework adapted to diverse ecological niches — the same biochemical logic applied to different substrates and energy sources [ESTABLISHED].

## 13. Metabolic Modeling and Flux Analysis

Central carbon metabolism is the most extensively modeled microbial subsystem [ESTABLISHED]. Genome-scale metabolic models (GSMMs) represent all reactions in the network and predict flux distributions under different conditions [ESTABLISHED]. Flux balance analysis (FBA) — described in detail in CH059 — predicts optimal growth and product formation by maximizing biomass subject to stoichiometric and thermodynamic constraints [ESTABLISHED].

**Metabolic flux analysis (MFA)** uses isotope tracers (¹³C, ¹⁵N) and mass spectrometry to measure actual fluxes through central pathways; it reveals how carbon is allocated between energy, biomass, and products in vivo [ESTABLISHED]. **¹³C metabolic flux analysis (¹³C-MFA)** is the gold standard for quantifying pathway activity and identifying rate-limiting steps [ESTABLISHED].

These methods are essential for metabolic engineering — they identify bottlenecks, quantify pathway fluxes, and validate models — and for understanding how microbes adapt metabolism to different environments [ESTABLISHED].

## 14. Conclusion and Synthesis

Central carbon metabolism is the core engine of microbial life: glycolysis (EMP or ED) converts sugars to pyruvate; the PPP generates NADPH and pentoses; PDH and the TCA cycle oxidize acetyl-CoA to CO₂ with maximal reducing power; the glyoxylate cycle enables growth on C₂ compounds; and gluconeogenesis synthesizes glucose when needed [ESTABLISHED]. The network's conservation across domains — with variations reflecting evolutionary history and ecological niche — makes it both a fundamental biological principle and a primary target for metabolic engineering and drug development [ESTABLISHED].

## Cross-References

- Chapter 50 (Nutrition and Energy Metabolism; MMC-10-050) — trophic classifications
- Chapter 53 (Respiration and Fermentation; MMC-10-053) — ETC and fermentation products
- Chapter 54 (Autotrophy and Nitrogen Fixation; MMC-10-054) — CO₂ fixation and N₂ fixation
- Division 20 (Cellular Processes) — growth and division
- Division 47 (Synthetic Biology) — metabolic engineering applications
- Division 56 (Omics) — metabolomics and flux analysis

## References / Further Reading

- Berg JM, Tymoczko JL, Stryer L. *Biochemistry* (8th ed., 2015) — standard biochemistry textbook
- Price ND, et al. (2003) *Nat Biotechnol* 21:275 — FBA and metabolic modeling
- Shlomi T, et al. (2011) *Nat Rev Microbiol* 9:661 — metabolic engineering review
- Saxe JB, et al. (2020) *Metab Eng* 61:43 — central carbon metabolism review
- Stephanopoulos G, Sinskey AJ. (1993) *Biotechnol Bioeng* 41:809 — metabolic engineering principles
- Kornberg H. (1982) *Tricarboxylic Acid Cycle* — classic TCA reference
- Stryer L. (1995) *Biochemistry* — enzyme mechanisms
- Kanehisa M, et al. (2019) *Nucleic Acids Res* 47:D462 — KEGG pathway database
