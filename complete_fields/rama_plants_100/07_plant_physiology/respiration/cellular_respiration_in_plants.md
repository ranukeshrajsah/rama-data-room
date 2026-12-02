---
title: Cellular Respiration in Plants
corpus_id: plants
domain: 07_plant_physiology
subdomain: respiration
topic: cellular_respiration_in_plants
document_type: mechanism
biological_scale: cellular
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/respiration/cellular_respiration_in_plants.md
---

**Cellular respiration** in plants is the mitochondrial oxidative process that converts organic molecules — primarily carbohydrates produced by photosynthesis — into ATP, CO₂, and water. It provides the energy and carbon skeletons for biosynthesis, nutrient uptake, transport, growth, and stress responses, and operates continuously in all plant cells (photosynthetic and non-photosynthetic) throughout the day and night. Plant respiration differs from animal respiration in several respects: it is tightly coupled to photosynthesis (consuming some of the carbon fixed), it involves alternative oxidase and uncoupling pathways that dissipate energy as heat, and it operates in organs (roots, seeds, fruits) that may have very different energy demands than leaves.

## Overview of respiratory pathways

Plant mitochondrial respiration comprises three coupled stages:

1. **Glycolysis** (cytoplasm): glucose → 2 pyruvate, producing 2 ATP and 2 NADH.
2. **Pyruvate oxidation and the tricarboxylic acid (TCA) cycle** (mitochondrial matrix): pyruvate → acetyl-CoA → CO₂ + NADH + FADH₂ + GTP.
3. **Electron transport chain and oxidative phosphorylation** (inner mitochondrial membrane): NADH and FADH₂ → O₂ → H₂O, pumping protons to generate ATP.

Alternative pathways bypass parts of this system — see `alternative_respiratory_pathways.md`.

## Glycolysis

Glycolysis is the cytoplasmic pathway that oxidizes glucose to pyruvate:

**Glucose + 2NAD⁺ + 2ADP + 2Pi → 2 pyruvate + 2NADH + 2ATP + 2H₂O + 2H⁺**

Key steps:

- **Hexokinase**: glucose → glucose-6-phosphate (ATP → ADP).
- **Phosphofructokinase (PFK)**: the committed, rate-limiting step — fructose-6-phosphate → fructose-1,6-bisphosphate (ATP → ADP). PFK is inhibited by ATP and activated by AMP/ADP — classic feedback regulation.
- **Glyceraldehyde-3-phosphate dehydrogenase (GAPDH)**: produces NADH.
- **Pyruvate kinase**: the final ATP-producing step — phosphoenolpyruvate → pyruvate (ATP generated). In plants, pyruvate kinase is allosterically regulated.

Plant glycolysis also involves **alternative glycolytic enzymes** (e.g., pyrophosphate-dependent phosphofructokinase, PFP) that bypass ATP-dependent steps — important in some tissues and stress conditions.

## Pyruvate oxidation and the TCA cycle

Pyruvate enters mitochondria and is oxidized by the **pyruvate dehydrogenase complex (PDC)**:

Pyruvate + CoA + NAD⁺ → acetyl-CoA + CO₂ + NADH + H⁺

The TCA cycle (also called the Krebs cycle or citric acid cycle) then oxidizes acetyl-CoA:

- **Citrate synthase**: acetyl-CoA + oxaloacetate → citrate.
- **Isocitrate dehydrogenase**: isocitrate → α-ketoglutarate + CO₂ + NADH.
- **α-ketoglutarate dehydrogenase**: α-ketoglutarate → succinyl-CoA + CO₂ + NADH.
- **Succinyl-CoA synthetase**: succinyl-CoA → succinate + GTP (substrate-level phosphorylation).
- **Succinate dehydrogenase**: succinate → fumarate + FADH₂ (also part of ETC).
- **Fumarase**: fumarate → malate.
- **Malate dehydrogenase**: malate → oxaloacetate + NADH.

Net per acetyl-CoA: 3 NADH + 1 FADH₂ + 1 GTP + 2 CO₂. The TCA cycle is amphibolic — it provides intermediates for amino acid, lipid, and secondary metabolite synthesis, not just energy.

## Mitochondrial electron transport and oxidative phosphorylation

The inner mitochondrial membrane contains the electron transport chain (ETC) that oxidizes NADH and FADH₂, pumping protons to generate ATP:

### Complex I (NADH dehydrogenase)

NADH → ubiquinone (Q), pumping 4H⁺. In plants, Complex I can be bypassed by **alternative NADH dehydrogenases (NDs)** — see `alternative_respiratory_pathways.md`.

### Complex II (succinate dehydrogenase)

Succinate → FADH₂ → Q. No proton pumping.

### Complex III (cytochrome bc₁ complex)

QH₂ → cytochrome c, pumping 4H⁺ via the Q cycle.

### Complex IV (cytochrome c oxidase)

Cytochrome c → O₂ → H₂O, pumping 2H⁺.

### ATP synthase (Complex V)

Protons flow back through ATP synthase (F₀F₁), driving ATP synthesis — oxidative phosphorylation. The P/O ratio (ATP per NADH) is ~2.5 for NADH and ~1.5 for FADH₂ in plants (estimates vary; lower than theoretical due to proton leak).

### Proton leak and uncoupling

Plant mitochondria have significant **proton leak** across the inner membrane — uncoupled respiration that dissipates energy as heat without ATP synthesis. This is important in thermogenesis (e.g., skunk cabbage, *Symplocarpus*) and in maintaining respiratory rates.

## Respiratory substrates

Plants respire different substrates depending on tissue and conditions:

- **Carbohydrates**: sucrose, glucose, starch — the primary respiratory substrate in most tissues.
- **Organic acids**: malate, citrate — important in roots, seeds, and CAM plants (malate from CAM decarboxylation feeds respiration).
- **Lipids**: fatty acids via β-oxidation → acetyl-CoA — important in oilseeds and during germination.
- **Amino acids**: deaminated to TCA cycle intermediates — important under N stress or in protein mobilization.
- **Photorespiratory products**: glycerate, serine — link photorespiration to respiration (see `photorespiration_vs_respiration.md`).

## Tissue-specific respiration

Respiration rates vary enormously among tissues:

- **Roots**: high respiration to support nutrient uptake, growth, and ion transport — often the dominant respiratory cost in plants.
- **Leaves**: daytime respiration is partially masked by photosynthesis; night respiration is significant (~30–50% of daily fixed carbon is respired, estimates vary).
- **Fruits and seeds**: variable — climacteric fruits (tomato, banana) show respiratory bursts during ripening; seeds have low metabolism until germination.
- **Meristems and growing tissues**: high respiration for biosynthesis.

## Respiration and photosynthesis coupling

Plant respiration and photosynthesis are tightly coupled:

- **Daytime**: leaf respiration consumes some of the O₂ and CO₂ produced by photosynthesis; net gas exchange is the difference.
- **Carbon balance**: ~30–50% of daily fixed carbon is respired back to CO₂ in leaves; the rest supports growth.
- **Photorespiration link**: photorespiratory intermediates feed into mitochondrial metabolism (glycine decarboxylase produces NADH; serine feeds into metabolism).
- **Mitochondrial respiration in light**: continues during photosynthesis, supporting biosynthesis and providing ATP for the Calvin cycle indirectly.

## Measurement of plant respiration

- **Gas exchange**: CO₂ efflux and O₂ uptake measured by infrared gas analyzers or oxygen electrodes.
- **Oxygen consumption**: Clark-type electrodes or optical oxygen sensors in tissue slices.
- **ATP production**: luciferase assays or ³¹P NMR.
- **Alternative pathway activity**: measured by inhibitors (AOX inhibitors like SHAM) or by the ratio of cytochrome to alternative pathway flux (using O₂ isotope discrimination or inhibitors).

## Regulation of respiration

Respiration is regulated by:

- **Substrate availability**: ADP/ATP ratio, NADH/NAD⁺ ratio, substrate supply.
- **Oxygen availability**: anaerobic conditions switch to fermentation (see `fermentation_in_plants.md`).
- **Temperature**: Q₁₀ ~2 (respiration roughly doubles per 10 °C rise).
- **Nutrient status**: N and P availability affect respiratory capacity.
- **Developmental stage**: meristematic vs. mature tissues; stress responses.

## Respiration and yield

Respiration is the largest carbon cost in plants — typically consuming 30–50% of daily fixed carbon (estimates vary). Reducing respiration could theoretically increase yield, but respiration is essential for energy production, biosynthesis, and stress responses. The challenge is reducing "wasteful" respiration (maintenance respiration, alternative oxidase activity) without compromising essential functions. Some strategies include: reducing maintenance respiration through more efficient metabolism; shifting carbon allocation from respiration to growth; and engineering alternative oxidase regulation. However, respiration is tightly integrated with all metabolic processes — simple reductions often have pleiotropic effects.

## Respiration in different plant organs

Respiration rates vary enormously among organs and developmental stages. Root respiration is often the largest component of whole-plant respiration — supporting nutrient uptake, growth, and ion transport. Leaf respiration is partially masked by photosynthesis during the day but significant at night. Seeds have very low respiration until germination, when it increases dramatically to mobilize reserves. Fruits show variable patterns — climacteric fruits have respiratory bursts during ripening; non-climacteric fruits have more gradual increases. Understanding organ-specific respiration is important for modeling whole-plant carbon balance and for targeting respiratory efficiency improvements.

## Respiration and stress responses

Respiration increases under most stresses — drought, salinity, cold, heat, pathogen attack — as plants allocate more energy to defense and repair. However, severe stress can also inhibit respiration (e.g., flooding stops aerobic respiration entirely). The stress-induced increase in respiration is partly due to increased maintenance costs (repairing damage) and partly due to alternative oxidase activity (dissipating excess reducing power). Understanding how respiration responds to stress is important for predicting plant carbon balance under stress — stressed plants may respire more but photosynthesize less, leading to carbon deficit.

## Respiration and climate change

Respiration is a major component of the terrestrial carbon cycle — plants respire ~60 billion tonnes C/year globally (estimates vary). Rising temperatures increase respiration rates (Q₁₀ ~2), potentially turning some ecosystems from carbon sinks to sources. Understanding respiration's temperature sensitivity is essential for predicting carbon cycle feedbacks under climate change.

## Respiration and plant development

Respiration rates vary with developmental stage: meristematic tissues have high respiration for biosynthesis; mature leaves have moderate respiration; senescing tissues have declining respiration as metabolism shuts down; and seeds have very low respiration until germination. Understanding developmental regulation of respiration is important for predicting plant responses to stress and for modeling whole-plant carbon balance.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Hopkins, W.G. (2008). *Introduction to Plant Physiology*, 3rd ed. Wiley.
- Amthor, J.S. (2000). The McCree–de Wit–Penning de Vries-Thornley chain. *Annals of Botany* 86: 627–637.
- Fernie, A.R. et al. (2004). The regeneration of NADPH in plant mitochondria. *Trends in Plant Science* 9: 554–562.
- Sweetlove, L.J. et al. (2010). Not just a power plant. *Trends in Plant Science* 15: 442–452.
- Millar, A.H. et al. (2011). Exploring the function-location nexus. *Trends in Plant Science* 16: 354–362.
