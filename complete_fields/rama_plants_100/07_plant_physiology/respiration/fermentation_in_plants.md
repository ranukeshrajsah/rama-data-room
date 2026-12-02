---
title: Fermentation in Plants and Anaerobic Respiration
corpus_id: plants
domain: 07_plant_physiology
subdomain: respiration
topic: fermentation_in_plants
document_type: mechanism
biological_scale: cellular — organismal
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/respiration/fermentation_in_plants.md
---

**Fermentation** in plants is the anaerobic metabolic pathway that regenerates NAD⁺ from NADH when oxygen is unavailable or insufficient for mitochondrial respiration. It allows glycolysis to continue producing ATP (2 ATP per glucose) in the absence of O₂, at the cost of incomplete oxidation of glucose. Plant fermentation primarily produces **ethanol** (via alcohol dehydrogenase) and **lactate** (via lactate dehydrogenase) — though ethanol is the dominant product in most plants. Fermentation is essential for surviving temporary oxygen deprivation (flooding, waterlogging) but is energetically inefficient and produces toxic metabolites that limit its duration.

## Why fermentation is necessary

Under anaerobic conditions:

- **Mitochondrial respiration stops**: without O₂, the electron transport chain cannot function — no oxidative phosphorylation, no NAD⁺ regeneration.
- **Glycolysis requires NAD⁺**: the GAPDH reaction (glyceraldehyde-3-phosphate → 1,3-bisphosphoglycerate) requires NAD⁺ as electron acceptor. Without NAD⁺ regeneration, glycolysis stops after ~2 steps.
- **Fermentation regenerates NAD⁺**: by reducing pyruvate (or acetaldehyde) to ethanol or lactate, NADH is oxidized back to NAD⁺, allowing glycolysis to continue.

The net fermentation reaction: glucose → 2 ethanol + 2 CO₂ + 2 ATP (or glucose → 2 lactate + 2 ATP).

## Plant fermentation pathways

### Alcoholic fermentation

The dominant pathway in most plants:

1. **Pyruvate decarboxylase (PDC)**: pyruvate → acetaldehyde + CO₂.
2. **Alcohol dehydrogenase (ADH)**: acetaldehyde + NADH + H⁺ → ethanol + NAD⁺.

ADH is the key enzyme — it regenerates NAD⁺ and detoxifies acetaldehyde (which is toxic). Plants have multiple ADH isoforms (typically 2–6 genes per genome) with different subcellular localization, kinetics, and regulation.

### Lactate fermentation

A minor pathway in most plants:

- **Lactate dehydrogenase (LDH)**: pyruvate + NADH + H⁺ → lactate + NAD⁺.

Lactate fermentation is more common in animals but occurs in some plant tissues — particularly in roots under O₂ deficiency and in some specialized tissues. Lactate accumulation can lower cytoplasmic pH, contributing to acid injury.

### GABA shunt

Under hypoxia, plants also activate the **GABA shunt** — a pathway that bypasses parts of the TCA cycle:

- Glutamate → GABA (via glutamate decarboxylase, GAD)
- GABA → succinic semialdehyde (via GABA transaminase, GABA-T)
- Succinic semialdehyde → succinate (via succinic semialdehyde dehydrogenase, SSADH)

This pathway produces succinate without NADH generation, helping maintain redox balance and providing TCA cycle intermediates when the cycle is impaired.

## Regulation of fermentation

### ADH regulation

- **Gene expression**: ADH genes are strongly induced by hypoxia — among the most rapidly induced genes in plant flooding responses. Induction occurs within minutes to hours.
- **Protein stability**: ADH protein is stabilized under anaerobic conditions.
- **pH dependence**: ADH activity is optimal at cytoplasmic pH (~7); acidification inhibits it.

### PDC regulation

PDC is also induced by hypoxia but is less well characterized than ADH.

### Energy charge regulation

High ADP/ATP ratio (low energy charge) activates glycolysis and fermentation; high ATP inhibits them.

## Fermentation and flooding stress

Flooding and waterlogging are major agricultural stresses affecting ~10% of arable land. Plants respond to O₂ deficiency through:

- **Fermentation**: rapid activation of ADH and PDC to maintain ATP production.
- **Aerenchyma formation**: programmed cell death creates gas-filled channels (aerenchyma) that transport O₂ from shoots to roots — a structural adaptation to flooding (see `stress_physiology/flooding_and_hypoxia.md`).
- **Shoot elongation**: some species (e.g., rice) elongate rapidly to reach the surface (escape strategy).
- **Quiescence**: other species (e.g., waterlogging-tolerant barley) suppress growth to conserve energy.

### Duration limits

Fermentation can sustain plants for hours to days depending on:

- **Carbohydrate reserves**: glycolysis requires glucose; reserves are finite.
- **Toxicity**: ethanol and acetaldehyde accumulation damages membranes and proteins.
- **Acidosis**: lactate and other organic acids lower pH.
- **Energy inefficiency**: 2 ATP per glucose vs. ~30–32 for aerobic respiration — unsustainable long-term.

Most plants cannot survive more than a few days of complete anoxia; flooding tolerance depends on partial O₂ supply via aerenchyma or shoot emergence.

## Fermentation in germinating seeds

Many seeds germinate under hypoxic conditions (e.g., flooded soils, deep planting) and rely on fermentation initially:

- **Cereal grains**: rice, wheat, barley — ADH activity is high during early germination.
- **Oilseeds**: soybean, castor — fermentation supports early seedling growth.
- **Legumes**: pea, bean — fermentation during imbibition.

As seedlings develop roots and shoots reach oxygenated zones, fermentation is replaced by aerobic respiration. Some seeds have **hypoxia-tolerant** varieties bred for flooded conditions (e.g., flood-tolerant rice).

## Fermentation and fruit ripening

Some fruits show fermentation during ripening or storage:

- **Climacteric fruits**: tomato, banana, apple — respiratory bursts during ripening can produce ethanol if O₂ is limited.
- **Modified atmosphere storage**: controlled O₂/CO₂ atmospheres can induce fermentation — used to extend storage life but must be carefully controlled to avoid off-flavors.

## Comparison with aerobic respiration

| Feature | Aerobic respiration | Fermentation |
|---------|-------------------|--------------|
| Location | Mitochondria | Cytoplasm |
| O₂ requirement | Required | Not required |
| ATP yield | ~30–32 ATP/glucose | 2 ATP/glucose |
| NAD⁺ regeneration | ETC (oxidative phosphorylation) | ADH/LDH |
| Products | CO₂ + H₂O | Ethanol/lactate + CO₂ |
| Efficiency | High | Low (~6%) |
| Duration sustainable | Indefinite | Hours to days |

## Evolutionary context

Fermentation is an ancient pathway — it predates oxygenic photosynthesis and aerobic respiration. The ADH enzyme is present in virtually all plants and is one of the most conserved metabolic enzymes. Its retention in plants reflects the universal need to survive temporary O₂ deprivation — a common stress in waterlogged soils, dense tissues, and germinating seeds.

## Fermentation and seed germination

Many seeds rely on fermentation during early germination because they germinate in oxygen-limited environments (soil, dense litter, flooded conditions). The ADH pathway is highly active in germinating seeds of cereals, legumes, and oilseeds — providing the ATP needed for reserve mobilization and early growth until roots reach oxygenated zones. Some seeds have evolved hypoxia tolerance — rice varieties bred for flooded conditions can germinate and grow under complete submergence for days. Understanding fermentation's role in germination is important for breeding flood-tolerant crops and for understanding seed ecology.

## Fermentation products and their fate

Fermentation products are not just waste — they have physiological roles. Ethanol can be reoxidized to acetaldehyde and acetate when O₂ becomes available (alcohol dehydrogenase is reversible). Acetate can be used for biosynthesis or exported. Lactate can be converted back to pyruvate. Some fermentation products (e.g., GABA, succinate from the GABA shunt) feed into the TCA cycle when respiration resumes. Understanding the fate of fermentation products is important for predicting plant recovery after flooding — species that efficiently recycle fermentation products recover faster.

## Fermentation and anaerobic germination

Many seeds germinate under hypoxic conditions — in waterlogged soils, deep planting, or dense litter — and rely on fermentation for early energy. Rice varieties bred for flooded conditions can germinate and grow under complete submergence for days — a remarkable adaptation. The ADH pathway is highly active in germinating seeds of cereals, legumes, and oilseeds — providing ATP for reserve mobilization until roots reach oxygenated zones. Understanding fermentation's role in germination is important for breeding flood-tolerant crops.

## Fermentation and flooding tolerance

Fermentation is essential for surviving flooding — it provides the ATP needed for maintenance and growth when aerobic respiration is impossible. The duration of flooding tolerance depends on carbohydrate reserves (glycolysis requires glucose) and on the ability to detoxify fermentation products (ethanol, acetaldehyde). Species with high fermentation capacity and large carbohydrate reserves survive longer flooding — explaining why some species tolerate weeks of waterlogging while others die in days.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Hopkins, W.G. (2008). *Introduction to Plant Physiology*, 3rd ed. Wiley.
- Dennis, E.S. et al. (2000). Molecular biology of anaerobic responses in plants. *Trends in Biochemical Sciences* 25: 374–378.
- Geigenberger, P. (2003). Metabolic control in plant mitochondria. *Biochimica et Biophysica Acta* 1606: 51–60.
- Shingaki-Wells, R.N. et al. (2011). GABA and γ-hydroxybutyrate shunts. *Plant Physiology* 156: 899–912.
- Bailey-Serres, J. et al. (2012). Plant responses to flooding stress. *Plant Physiology* 159: 624–633.
