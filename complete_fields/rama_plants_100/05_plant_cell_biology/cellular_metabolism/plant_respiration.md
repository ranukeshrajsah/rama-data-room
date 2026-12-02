---
title: Plant Respiration
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_metabolism
topic: plant_respiration
document_type: foundations
biological_scale: cellular
geographic_scope: global — all eukaryotic plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_metabolism/plant_respiration.md
---

**Respiration** is the process by which plants oxidize organic compounds to release energy as ATP — the complementary process to photosynthesis. While photosynthesis fixes carbon using light energy, respiration releases energy stored in carbohydrates to power cellular processes. Plant respiration occurs in mitochondria and involves glycolysis, the TCA cycle, and oxidative phosphorylation; it is also intimately linked to photorespiration, nitrogen metabolism, and stress responses.

## Glycolysis

**Glycolysis** (Embden-Meyerhof-Parnas pathway) converts glucose to pyruvate in the cytosol:

1. **Glucose phosphorylation** — hexokinase converts glucose to glucose-6-phosphate using ATP.
2. **Isomerization** — phosphoglucose isomerase converts G6P to fructose-6-phosphate.
3. **Second phosphorylation** — phosphofructokinase converts F6P to fructose-1,6-bisphosphate using ATP.
4. **Cleavage** — aldolase cleaves F1,6BP to glyceraldehyde-3-phosphate (G3P) and dihydroxyacetone phosphate.
5. **Oxidation** — G3P is oxidized to 1,3-bisphosphoglycerate by glyceraldehyde-3-phosphate dehydrogenase, producing NADH.
6. **Substrate-level phosphorylation** — phosphoglycerate kinase and pyruvate kinase produce ATP.
7. **Pyruvate formation** — pyruvate kinase converts phosphoenolpyruvate to pyruvate, producing ATP.

Net yield per glucose: 2 pyruvate + 2 ATP + 2 NADH.

## Pyruvate dehydrogenase complex

Pyruvate enters mitochondria and is oxidatively decarboxylated by the **pyruvate dehydrogenase complex (PDC)** to acetyl-CoA, producing CO₂ and NADH. PDC is regulated by phosphorylation (inactive) and dephosphorylation (active).

## TCA cycle (tricarboxylic acid cycle / Krebs cycle / citric acid cycle)

The TCA cycle oxidizes acetyl-CoA to CO₂, producing NADH and FADH₂:

1. **Citrate synthase** — acetyl-CoA + oxaloacetate → citrate.
2. **Aconitase** — citrate → isocitrate.
3. **Isocitrate dehydrogenase** — isocitrate → α-ketoglutarate + CO₂ + NADH.
4. **α-Ketoglutarate dehydrogenase** — α-KG → succinyl-CoA + CO₂ + NADH.
5. **Succinyl-CoA synthetase** — succinyl-CoA → succinate + GTP.
6. **Succinate dehydrogenase** — succinate → fumarate + FADH₂.
7. **Fumarase** — fumarate → malate.
8. **Malate dehydrogenase** — malate → oxaloacetate + NADH.

Net yield per acetyl-CoA: 3 NADH + 1 FADH₂ + 1 GTP + 2 CO₂.

## Oxidative phosphorylation

NADH and FADH₂ donate electrons to the **electron transport chain (ETC)**:

- **Complex I (NADH dehydrogenase)** — oxidizes NADH, pumps protons.
- **Complex II (succinate dehydrogenase)** — oxidizes FADH₂, no proton pumping.
- **Complex III (cytochrome *bc₁*)** — transfers electrons from ubiquinol to cytochrome *c*, pumps protons.
- **Complex IV (cytochrome *c* oxidase)** — transfers electrons to O₂, pumps protons.
- **ATP synthase** — uses proton gradient to produce ATP.

### Alternative respiratory pathways

Plants possess alternative respiratory pathways absent from animals:

- **Alternative oxidase (AOX)** — a cyanide-insensitive terminal oxidase that bypasses complexes III and IV, dissipating energy as heat; engaged under stress.
- **Alternative NADH dehydrogenases (NDs)** — feed electrons into the chain without proton pumping; allow respiration when complex I is inhibited.

## Anaplerotic reactions

The TCA cycle intermediates are drained by biosynthesis (amino acid synthesis, lipid synthesis), requiring **anaplerotic reactions** to replenish them:

- **PEP carboxylase** — fixes CO₂ to PEP, producing oxaloacetate.
- **Malic enzyme** — decarboxylates malate to pyruvate.
- **Pyruvate carboxylase** — fixes CO₂ to pyruvate (in some plants).

## Respiratory substrates

Plants respire a variety of substrates:

- **Carbohydrates** — glucose, sucrose, starch (via glycolysis and TCA).
- **Organic acids** — malate, citrate, oxalate (via TCA).
- **Amino acids** — via transamination and deamination.
- **Lipids** — via β-oxidation in peroxisomes and mitochondria.
- **Proteins** — via proteolysis and amino acid catabolism.

## Photorespiration

Photorespiration is a light-dependent process that recycles the wasteful product of RuBisCO oxygenation — see `cellular_metabolism/photosynthetic_metabolism.md` and `cellular_metabolism/carbohydrate_metabolism.md`.

## Regulation

Respiration is regulated by:

- **Adenylate energy charge** — high ATP/ADP ratio inhibits respiration.
- **Substrate availability** — carbohydrate supply regulates respiration rate.
- **Oxygen** — respiration requires O₂; anaerobic respiration produces ethanol or lactate.
- **Temperature** — respiration increases with temperature (Q₁₀ ~2).
- **Stress** — drought, salinity, and pathogen attack alter respiration rates and pathways.

## Detailed respiratory chain mechanism

### Electron transport chain complexes

- **Complex I (NADH dehydrogenase)** — oxidizes NADH to NAD⁺, transfers electrons to ubiquinone, pumps 4 H⁺ per NADH.
- **Complex II (succinate dehydrogenase)** — oxidizes succinate to fumarate, transfers electrons to ubiquinone; no proton pumping.
- **Complex III (cytochrome *bc₁*)** — transfers electrons from ubiquinol to cytochrome *c* via the Q-cycle; pumps 4 H⁺ per 2 electrons.
- **Complex IV (cytochrome *c* oxidase)** — transfers electrons to O₂, producing water; pumps 2 H⁺ per 2 electrons.
- **ATP synthase (complex V)** — uses proton gradient to produce ATP from ADP + Pi.

### Proton motive force

The electron transport chain pumps protons from the matrix to the intermembrane space, creating a proton gradient (proton motive force) of ~150–200 mV. This drives ATP synthesis through ATP synthase — approximately 3 H⁺ per ATP.

### P/O ratio

The P/O ratio (ATP produced per oxygen atom reduced) is approximately:

- **NADH** — ~2.5 ATP per NADH (modern estimate; classical value 3).
- **FADH₂** — ~1.5 ATP per FADH₂ (classical value 2).

The lower values reflect proton leak and alternative pathways.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Millar, A. H., Whelan, J., Soole, K. L., & Day, D. A. (2011). Organization and regulation of mitochondrial respiration in plants. *Annual Review of Plant Biology*, 62, 79–104.
- Atkin, O. K., et al. (2000). Partitioning of electron transport between the cytochrome and alternative pathways in leaves. *Plant Physiology*, 122(1), 127–136.
- Fernie, A. R., & Tcherkez, G. (2017). Metabolic origins of photorespiratory glycolate. *Trends in Plant Science*, 22(1), 10–18.
