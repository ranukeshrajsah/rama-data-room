---
title: Plant Age Structure and Life Tables — Demographic Analysis
corpus_id: plants
domain: 10_plant_ecology
subdomain: population_ecology
topic: age_structure_and_life_tables
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/10_plant_ecology/population_ecology/age_structure_and_life_tables.md
---

**Age structure** is the distribution of individuals in a plant population across age or size classes. **Life tables** are demographic tools that track survival and fecundity through life stages, providing the data for population projection models. For plants, age structure and life tables are complicated by modular growth, clonal reproduction, variable growth rates, and the difficulty of determining age — but they remain essential tools for understanding population dynamics and predicting population trajectories (see `plant_population_dynamics.md`, `population_viability.md`).

## Age structure

### Age classes vs. size classes

Plant populations can be structured by:

- **Age classes** — individuals grouped by chronological age (years since germination).
- **Size classes** — individuals grouped by size (height, biomass, diameter).
- **Stage classes** — individuals grouped by developmental stage (seed, seedling, juvenile, adult, reproductive).

**Size and stage structure** are often more informative than age for plants because:

- Growth rates vary — individuals of the same age can differ enormously in size.
- Reproductive output correlates with size, not age.
- Survival correlates with size, not age.
- Age is difficult to determine for many species (especially trees, where growth rings may be absent or unreliable).

### Age structure analysis

Age structure reveals population history and predicts future dynamics:

- **Expanding populations** — many young individuals, few old; population growing.
- **Stable populations** — balanced age distribution; population stable.
- **Declining populations** — few young individuals, many old; population declining.

For plants, age structure is often inferred from size structure using growth models, or from cohort studies tracking marked individuals.

## Life tables

### Life table construction

Life tables track cohorts of individuals through life stages:

- **Cohort life tables** — follow a single cohort (e.g., seeds germinated in a given year) through time.
- **Static life tables** — sample individuals of different ages at one time, assuming stable population structure.

For plants, life tables typically track **size or stage classes** rather than age classes:

- **Survivorship (lx)** — proportion of individuals surviving to each stage.
- **Fecundity (mx)** — average number of offspring produced by individuals in each stage.
- **Transition probabilities** — probability of moving from one stage to another (growth, reproduction, death).

### Key life table parameters

- **Survivorship curve** — plots lx against stage/age; types include Type I (low juvenile mortality, high old-age mortality), Type II (constant mortality), Type III (high juvenile mortality, low adult mortality).
- **Net reproductive rate (R0)** — expected lifetime reproduction per individual; R0 > 1 means population grows.
- **Generation time (T)** — average time between birth and reproduction.
- **Intrinsic rate of increase (r)** — exponential growth rate; r = ln(R0)/T.

### Plant-specific life table challenges

- **Modular growth** — plants grow by adding modules (leaves, stems, roots); individuals are not fixed.
- **Clonal reproduction** — ramets may reproduce independently; genets may persist indefinitely.
- **Variable environment** — transition probabilities vary with environmental conditions.
- **Seed banks** — dormant seeds complicate life table analysis; seeds may remain in the bank for years before germinating.

## Matrix population models

### Leslie matrices

**Leslie matrices** project population growth based on age- or stage-specific transition probabilities:

- **Survival probabilities** — probability of surviving from one stage to the next.
- **Growth probabilities** — probability of growing from one stage to the next.
- **Fecundity** — offspring produced by each stage.

Matrix models can project population growth over multiple generations, identify critical life stages (elasticity analysis), and evaluate management scenarios.

### Integral projection models

**Integral projection models** (IPMs) use continuous size distributions rather than discrete stages, providing more accurate projections for species with continuous growth. IPMs are particularly useful for plants because size is often a better predictor of fate than discrete stages.

### Applications

- **Population viability analysis** — assessing extinction risk under different scenarios.
- **Management** — identifying which life stages are most critical for population persistence.
- **Conservation** — predicting population responses to habitat changes.
- **Harvest management** — determining sustainable harvest rates for exploited species.

## Demographic analysis in plants

### Long-term monitoring

Plant demography requires long-term data:

- **Permanent plots** — marked individuals tracked over decades.
- **Cohort studies** — seeds or seedlings marked and followed through time.
- **Remote sensing** — satellite or drone imagery for large-scale monitoring.

### Challenges

- **Long generation times** — trees and some perennials have generation times of decades to centuries.
- **Environmental variability** — transition probabilities vary with weather, disturbance, and resource availability.
- **Stochasticity** — random events (fire, drought, storms) cause unpredictable mortality.

## Conservation applications

Demographic analysis is essential for plant conservation:

- **Population viability analysis (PVA)** — assessing extinction risk (see `population_viability.md`).
- **Reintroduction** — identifying critical life stages for successful establishment.
- **Habitat management** — managing disturbance, competition, and recruitment to maintain populations.
- **Climate change** — predicting range shifts and population responses.

## References

- Caswell, H. (2001) *Matrix Population Models*, 2nd ed. Sinauer.
- Silvertown, J. & Lovett-Doust, J. (1993) *Introduction to Plant Population Biology*, 3rd ed. Blackwell.
- Harper, J.L. (1977) *Population Biology of Plants*. Academic Press.
- Morris, W.F. & Doak, D.F. (2002) *Quantitative Conservation Biology: Theory and Practice of Population Viability Analysis*. Sinauer.
- Begon, M., Harper, J.L. & Townsend, C.R. (1996) *Ecology: Individuals, Populations, and Communities*, 3rd ed. Blackwell.
