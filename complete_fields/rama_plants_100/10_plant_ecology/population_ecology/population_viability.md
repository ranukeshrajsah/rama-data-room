---
title: Plant Population Viability — Extinction Risk and Conservation
corpus_id: plants
domain: 10_plant_ecology
subdomain: population_ecology
topic: population_viability
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/10_plant_ecology/population_ecology/population_viability.md
---

**Population viability analysis (PVA)** is the quantitative assessment of the probability that a plant population will persist or go extinct over a specified time period under current or future conditions. PVA integrates demographic data (survival, growth, reproduction), environmental stochasticity, and management scenarios to predict extinction risk and guide conservation decisions. It is a cornerstone of conservation biology, used to prioritize species, design reserves, and evaluate management actions (see `plant_population_dynamics.md`, `age_structure_and_life_tables.md`, `metapopulations_in_plants.md`).

## PVA methods

### Count-based PVA

The simplest PVA uses population counts over time to estimate growth rates and extinction risk:

- **Count data** — annual or periodic population censuses.
- **Trend analysis** — estimating whether populations are increasing, stable, or declining.
- **Quasi-extinction thresholds** — defining a population size below which extinction is likely.

Count-based PVA is simple but requires long-term data and assumes populations are well-mixed.

### Matrix-based PVA

**Matrix population models** provide more detailed PVA:

- **Demographic rates** — survival, growth, and reproduction probabilities for each life stage.
- **Stochastic projections** — incorporating environmental and demographic stochasticity.
- **Elasticity analysis** — identifying which life stages contribute most to population growth.
- **Sensitivity analysis** — evaluating which parameters most affect extinction risk.

Matrix models can project population growth over multiple generations and evaluate different management scenarios.

### Individual-based models (IBMs)

**Individual-based models** simulate each individual in the population:

- **Spatial structure** — individuals occupy specific locations.
- **Local interactions** — competition, mating, and dispersal occur locally.
- **Behavioral rules** — individuals respond to environmental conditions.

IBMs are computationally intensive but capture spatial and behavioral processes that matrix models miss.

## Key PVA parameters

### Extinction probability

The probability that a population will fall below a quasi-extinction threshold within a specified time:

- **Time horizon** — typically 50–100 years for long-lived species, shorter for annuals.
- **Quasi-extinction threshold** — population size below which extinction is likely (e.g., 50 individuals).
- **Confidence intervals** — uncertainty in demographic rates and environmental variation.

### Minimum viable population (MVP)

The smallest population size that can persist indefinitely:

- **Demographic MVP** — based on demographic stochasticity.
- **Genetic MVP** — based on loss of genetic diversity.
- **Environmental MVP** — based on environmental stochasticity.

MVP estimates vary widely among species and contexts; there is no universal MVP.

### Population growth rate (λ)

The finite rate of increase:

- **λ > 1** — population growing.
- **λ = 1** — stable.
- **λ < 1** — declining.

λ is sensitive to environmental conditions; populations may have λ > 1 in good years and λ < 1 in bad years.

## Threats to plant populations

### Habitat loss and fragmentation

- **Habitat loss** — direct destruction of habitat reduces population size.
- **Fragmentation** — habitat divided into isolated patches reduces connectivity and increases extinction risk.
- **Edge effects** — habitat edges have different conditions (more light, wind, predators) that affect plant populations.

### Climate change

- **Range shifts** — species may need to move to track suitable climates.
- **Phenological mismatch** — flowering times may become mismatched with pollinators (see `seasonal_reproduction.md`).
- **Extreme events** — droughts, floods, and storms may exceed species' tolerance.

### Invasive species

- **Competition** — invasive plants outcompete natives.
- **Herbivory** — invasive herbivores consume natives.
- **Pathogens** — invasive pathogens kill natives.

### Overexploitation

- **Harvesting** — overharvest of plants for food, medicine, or ornamentals.
- **Habitat degradation** — pollution, trampling, and other human impacts.

## PVA applications

### Conservation planning

- **Species prioritization** — identifying which species are most at risk.
- **Reserve design** — determining minimum reserve size and connectivity.
- **Management evaluation** — assessing which management actions most improve viability.

### Recovery planning

- **Recovery targets** — setting population size and habitat goals.
- **Monitoring** — tracking population responses to management.

### Climate adaptation

- **Assisted migration** — moving populations to suitable habitats.
- **Genetic rescue** — introducing genetic diversity to small populations.

## Limitations of PVA

- **Data requirements** — PVA requires extensive demographic data, often unavailable for rare species.
- **Model uncertainty** — projections are sensitive to model structure and parameter estimates.
- **Environmental change** — future conditions may differ from historical data.
- **Interactions** — PVA often treats populations in isolation; interactions with other species and the environment are complex.

## References

- Morris, W.F. & Doak, D.F. (2002) *Quantitative Conservation Biology: Theory and Practice of Population Viability Analysis*. Sinauer.
- Beissinger, S.R. & McCullough, D.R. (2002) *Population Viability Analysis*. University of Chicago Press.
- Caswell, H. (2001) *Matrix Population Models*, 2nd ed. Sinauer.
- Silvertown, J. & Lovett-Doust, J. (1993) *Introduction to Plant Population Biology*, 3rd ed. Blackwell.
- IUCN (2012) *Guidelines for Application of IUCN Red List Criteria at Regional and National Levels*, Version 4.0. IUCN.
