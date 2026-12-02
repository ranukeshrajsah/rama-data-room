---
title: Cell Metabolism in Animal Cells
corpus_id: animals
domain: 05_animal_cell_biology
subdomain: cell_functions
topic: cell_metabolism_integration
anatomical_system: cellular
document_type: foundations
biological_scale: cellular
geographic_scope: global — conserved metabolic pathways across animals
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/05_animal_cell_biology/cell_functions/cell_metabolism_integration.md
---

**Metabolism** — the sum of all chemical reactions in a cell — converts food into energy, building blocks, and information. Animal cells are heterotrophs: unlike plants, they cannot fix carbon and must obtain all energy and organic carbon from diet. The metabolic pathways of animal cells are therefore organized around extracting energy and materials from complex organic molecules — carbohydrates, fats, proteins — and integrating them with the cell's energetic and biosynthetic demands. This document covers the core pathways, their regulation, and how they vary across cell types and physiological states.

## The logic of animal metabolism

Animal metabolism operates on three principles:

1. **Energy extraction**: Catabolic pathways (glycolysis, β-oxidation, the citric acid cycle) oxidize organic molecules to CO₂ and H₂O, capturing energy in ATP and reducing equivalents (NADH, FADH₂).
2. **Biosynthesis**: Anabolic pathways build macromolecules — proteins from amino acids, lipids from acetyl-CoA, nucleotides from ribose — using energy and precursors from catabolism.
3. **Integration and regulation**: Hormones (insulin, glucagon, cortisol, thyroid hormone, catecholamines), allosteric enzymes, and substrate availability coordinate metabolism across tissues and over time (fed vs fasting, exercise vs rest, growth vs maintenance).

The cell does not "choose" pathways arbitrarily; metabolic flux is controlled at key regulatory enzymes and by the energy charge (ATP/ADP/AMP ratio) sensed by AMPK — the cell's master energy sensor.

## Carbohydrate metabolism

### Glycolysis

Glycolysis converts glucose to pyruvate in the cytosol, yielding 2 ATP and 2 NADH per glucose (net). It is anaerobic, universal, and rapid — the only pathway all cells can use for ATP when oxygen is absent or when glucose must be processed faster than mitochondria can handle. Ten enzymatic steps, three irreversible (hexokinase/glucokinase, phosphofructokinase-1, pyruvate kinase) — these are the main regulatory points. Insulin promotes glycolysis; glucagon and epinephrine inhibit it in liver.

In animals, glycolysis is especially important in:

- **Red blood cells** — no mitochondria, so glycolysis is their only ATP source; they also produce 2,3-bisphosphoglycerate (2,3-BPG) to modulate hemoglobin oxygen affinity.
- **Fast-twitch muscle** during intense exercise — anaerobic glycolysis produces lactate when oxygen delivery lags demand (the Cori cycle recycles lactate in liver).
- **Brain under hypoxia** — neurons rely heavily on glucose; glycolysis provides rapid but limited ATP.
- **Embryonic tissues and some tumors** — proliferating cells often favor glycolysis even in oxygen (the Warburg effect — see uncertainties).

### Gluconeogenesis

When dietary glucose is unavailable, the liver (and kidney cortex) synthesize glucose from non-carbohydrate precursors — lactate, amino acids (alanine), glycerol — via **gluconeogenesis**, essentially glycolysis in reverse but bypassing the three irreversible steps with distinct enzymes (pyruvate carboxylase, PEP carboxykinase, fructose-1,6-bisphosphatase, glucose-6-phosphatase). Gluconeogenesis is glucose-sparing: it maintains blood glucose for obligate glucose users (brain, red blood cells) during fasting. The Cori cycle — muscle lactate → liver glucose → muscle — is an energy-costly but glucose-preserving loop.

### Glycogen metabolism

Animals store glucose as **glycogen** — a branched polymer of glucose — in liver and muscle. Glycogen is synthesized by glycogen synthase (activated by insulin, inhibited by glucagon/epinephrine) and degraded by glycogen phosphorylase (activated by glucagon/epinephrine via cAMP–PKA, inhibited by insulin). Liver glycogen maintains blood glucose; muscle glycogen fuels local contraction. Glycogen storage diseases (e.g., von Gierke disease, Pompe disease) result from single-enzyme defects — classic demonstrations of compartmentalized metabolism.

### The pentose phosphate pathway

A parallel pathway to glycolysis that generates NADPH (for reductive biosynthesis and antioxidant defense) and ribose-5-phosphate (for nucleotide synthesis). Especially active in tissues needing NADPH — liver, adipose, red blood cells (antioxidant defense via glutathione), and rapidly dividing cells.

## Lipid metabolism

### Fatty-acid oxidation (β-oxidation)

Fatty acids are the most energy-dense fuel (~9 kcal/g vs ~4 for carbohydrate/protein). After activation to fatty-acyl-CoA and transport into mitochondria (via the carnitine shuttle — defects cause carnitine deficiency diseases), fatty acids undergo **β-oxidation**: cyclic removal of two-carbon units as acetyl-CoA, producing NADH and FADH₂ for the electron transport chain. Occurs in mitochondria; peroxisomal β-oxidation handles very-long-chain fatty acids and produces H₂O₂.

### Ketogenesis and ketolysis

During prolonged fasting or low carbohydrate intake, the liver converts acetyl-CoA (from β-oxidation) into **ketone bodies** (acetoacetate, β-hydroxybutyrate, acetone) — water-soluble fuels exported to brain, heart, and muscle. Ketogenesis is a survival adaptation: it provides energy when glucose is scarce and spares muscle protein. The brain can use ketones for ~60% of its energy during starvation. Diabetic ketoacidosis is pathological overproduction.

### Fatty-acid and lipid synthesis

When energy is abundant (fed state), the liver and adipose tissue synthesize fatty acids from acetyl-CoA via **fatty-acid synthase** (cytosolic, NADPH-dependent) — insulin-stimulated, inhibited by glucagon/epinephrine. Fatty acids are then esterified into triglycerides for storage (adipose) or membrane phospholipids/cholesterol esters. Cholesterol synthesis (mevalonate pathway) is also insulin-regulated; statins inhibit HMG-CoA reductase — the rate-limiting enzyme.

### Lipoprotein transport

Because lipids are hydrophobic, animals transport them in blood as **lipoproteins** — particles with a lipid core and apolipoprotein surface. Chylomicrons carry dietary fat from intestine; VLDL carries liver-made triglyceride; LDL delivers cholesterol to tissues; HDL scavenges cholesterol for return to liver. Dyslipoproteinemia is a major cardiovascular risk factor — the clinical significance of lipoprotein metabolism is one of medicine's best-established links between biochemistry and disease.

## Protein metabolism

Proteins are not primarily energy stores but are turned over continuously — synthesized and degraded. **Degradation** occurs via the ubiquitin–proteasome system (targeted, ATP-dependent) and lysosomal proteolysis (autophagy, endocytosis). **Amino acids** released are either reused for protein synthesis or deaminated and their carbon skeletons fed into glycolysis or the citric acid cycle (glucogenic or ketogenic amino acids). The urea cycle (in ureotelic animals — mammals, some amphibians) or uric acid (uricotelic — birds, reptiles, insects) or ammonia (ammonotelic — aquatic animals) disposes of nitrogen — see `excretion_and_osmoregulation.md`.

Essential amino acids cannot be synthesized by animals and must come from diet — the basis of nutritional requirements in ecology and agriculture.

## The citric acid cycle and oxidative phosphorylation

The **citric acid cycle** (Krebs cycle, tricarboxylic acid cycle) in the mitochondrial matrix oxidizes acetyl-CoA to CO₂, generating NADH, FADH₂, and GTP — the reducing equivalents feed the electron transport chain for oxidative phosphorylation (see `mitochondria_and_bioenergetics.md`). The cycle is amphibolic: it both catabolizes fuel and provides precursors for biosynthesis (amino acids, porphyrins, nucleotides). Anaplerotic reactions (e.g., pyruvate carboxylase) replenish cycle intermediates.

## Regulation: hormones, allostery, and the energy sensor

Metabolic regulation operates at multiple levels:

- **Allosteric regulation** — key enzymes (phosphofructokinase-1, pyruvate dehydrogenase, acetyl-CoA carboxylase, HMG-CoA reductase) are activated/inhibited by substrates, products, and energy indicators (ATP, AMP, NADH, citrate, acetyl-CoA, malonyl-CoA).
- **Hormonal regulation** — insulin (fed state: promotes glucose uptake, glycogen synthesis, fatty-acid synthesis, inhibits gluconeogenesis/lipolysis), glucagon (fasting: promotes gluconeogenesis, glycogenolysis, lipolysis, ketogenesis), cortisol (stress: catabolic, gluconeogenic), epinephrine/norepinephrine (acute stress: glycogenolysis, lipolysis, cardiac output), thyroid hormone (basal metabolic rate), leptin/adiponectin (adipose signaling). These hormones act through second messengers (cAMP, Ca²⁺, IP₃/DAG) and transcription factors.
- **Substrate-level regulation** — availability of glucose, fatty acids, amino acids, oxygen directly affects flux.
- **AMPK** — activated by rising AMP/ATP ratio (energy deficit); phosphorylates and inhibits anabolic enzymes, activates catabolic pathways — the cell's fuel gauge.
- **mTOR** — integrates amino-acid, energy, and growth-factor signals to regulate protein synthesis and cell growth.

## Tissue-specific metabolic specialization

Different tissues specialize metabolically:

- **Liver** — central metabolic hub: gluconeogenesis, glycogen storage, ketogenesis, urea synthesis, lipoprotein production, detoxification.
- **Adipose** — energy storage (triglyceride), endocrine organ (leptin, adiponectin, resistin), insulation.
- **Muscle** — glucose uptake (insulin-independent during exercise via contraction-stimulated GLUT4 translocation), glycogen use, fatty-acid oxidation during endurance, protein synthesis during recovery.
- **Brain** — obligate glucose user (with ketone adaptation during starvation), high oxidative demand, limited metabolic flexibility.
- **Heart** — prefers fatty acids (~60–70% of ATP) but uses glucose/lactate/ketones; extremely high mitochondrial density.
- **Kidney** — gluconeogenesis, but primarily excretory (see `excretion_and_osmoregulation.md`).

## Comparative and evolutionary perspectives

Metabolic pathways are deeply conserved — glycolysis, the citric acid cycle, and oxidative phosphorylation are nearly universal — but their deployment varies: hibernating mammals suppress metabolism and upregulate ketone use; desert animals minimize water loss in nitrogen excretion (uric acid); diving mammals tolerate hypoxia through metabolic suppression; ectotherms adjust enzyme kinetics and mitochondrial density with temperature. These variations show metabolism as a tunable system matched to ecological demand — see `thermoregulation_and_energy_budget.md` and `excretion_and_osmoregulation.md`.

## Uncertainties and active research

- The Warburg effect (aerobic glycolysis in cancer) — its mechanistic basis and whether it is adaptive or incidental — remains debated.
- The precise in vivo regulation of metabolic flux is incompletely mapped; most knowledge comes from in vitro and model systems.
- The role of mitochondrial metabolites as signaling molecules (e.g., succinate, itaconate, fumarate in immune signaling) is an emerging field.
- How metabolic pathways are rewired in disease (diabetes, cancer, neurodegeneration) is an active clinical research area.
- The evolutionary origins of specific pathways — particularly the citric acid cycle's exact history — remain debated.

## References

- Berg, J. M., Tymoczko, J. L. & Stryer, L. (2015). *Biochemistry*, 8th ed. W. H. Freeman.
- Nelson, D. L. & Cox, M. M. (2021). *Lehninger Principles of Biochemistry*, 8th ed. W. H. Freeman.
- Hardie, D. G., Ross, F. A. & Hawley, S. A. (2012). AMPK: a nutrient and energy sensor that maintains energy homeostasis. *Nature Reviews Molecular Cell Biology* 13: 251–262.
- Newsholme, E. A. & Leech, A. R. (2009). *Functional Biochemistry in Health and Disease*. Wiley-Blackwell.
- Calderwood, D. A. & Dedhar, S. (2000). Signaling and the actin cytoskeleton: more than meets the eye. *Biochemical and Biophysical Research Communications* 277: 643–650. (Context for metabolic-mechanical coupling.)
