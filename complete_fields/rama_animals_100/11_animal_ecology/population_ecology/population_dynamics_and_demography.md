---
title: Population Dynamics and Demography in Animals
corpus_id: animals
domain: 11_animal_ecology
subdomain: population_ecology
topic: population-dynamics-demography
document_type: foundations
biological_scale: population
geographic_scope: global — principles apply across taxa with noted exceptions
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: Begon, Townsend & Harper 2006; Ricklefs & Miller 2014; Caswell 2001
corpus_path: complete_fields/rama_animals_100/11_animal_ecology/population_ecology/population_dynamics_and_demography.md
---

Population ecology studies the abundance, distribution, and change of animal populations through time. Demography — the statistical study of birth, death, age structure, and reproduction — provides the numerical backbone of this field. This document introduces the core models and quantities of population ecology, with emphasis on what they assume, where they fail, and how ecologists apply them to real animals.

## Definitions and scope

A **population** is a group of individuals of the same species occupying a defined area and interacting (directly or indirectly) more with one another than with individuals elsewhere. In practice, population boundaries are often arbitrary, and many "species" are actually collections of semi-isolated subpopulations that exchange few individuals (see `metapopulations_and_dispersion.md`).

**Demography** quantifies vital rates: births (fecundity), deaths (mortality), immigration, emigration, and age structure. Combining these yields population trajectories over time.

## The life table

A life table partitions a cohort into age or stage classes and records, for each class, the probability of surviving to the next interval and the number of offspring produced. Two quantities recur:

- **Survivorship (l_x)**: the proportion of an initial cohort surviving to age *x*.
- **Fecundity (m_x)**: the mean number of female offspring produced per female of age *x*.

From a life table one can estimate the **net reproductive rate R₀** — the lifetime number of female offspring per female — and the **generation time**, and identify which age classes contribute most to population growth. For example, in many large mammals most mortality falls on juveniles, and reproductive value is concentrated in a narrow window of adult ages; in many small invertebrates with Type III survivorship, only a tiny fraction of offspring survive, so enormous fecundity is required for replacement.

Life tables are constructed either by following cohorts (longitudinal) or by sampling many ages at once (static/life-table reconstruction). The latter assumes a stable age distribution, which often fails in fluctuating populations — a caveat ecologists must check.

## Survivorship curves

Plotting log survivorship against age reveals three classic shapes, first described by Pearl (1928) and still useful heuristically:

- **Type I**: low juvenile mortality, most deaths late in life (typical of humans and many large mammals under protection).
- **Type II**: constant mortality risk at all ages (approximated by some birds, reptiles, and many invertebrates).
- **Type III**: massive early mortality, few survivors live long (common in broadcast-spawning fish, many insects, plants producing vast seed crops).

Real populations rarely fit exactly; survivorship often differs between sexes, between years, and between protected and unprotected conditions. These curves are descriptive, not explanatory — the mechanisms (predation, starvation, disease) must be studied separately.

## Population growth models

### Exponential growth

The simplest model assumes unlimited resources and constant per-capita birth and death rates:

*dN/dt = rN*, where *r* = per-capita rate of increase.

Solution: *N(t) = N₀e^(rt)*. Exponential growth produces a J-shaped curve on a linear scale and a straight line on a logarithmic scale. It is an idealization: no population grows exponentially for long.

### Logistic growth

The logistic model adds density dependence — per-capita growth slows as *N* approaches carrying capacity *K*:

*dN/dt = rN(1 − N/K)*.

This yields the familiar S-shaped curve. *K* is the population size at which birth and death rates balance. In practice, *K* is rarely constant: it shifts with resource availability, season, and disturbance.

### Real populations

Most animal populations do not follow either model smoothly. They fluctuate around some mean abundance, sometimes chaotically. Sources of fluctuation include:

- **Density-dependent factors**: competition, predation, disease transmission, and territoriality intensify as density rises. These tend to stabilize populations.
- **Density-independent factors**: weather events, floods, fires, and habitat destruction affect populations regardless of density. These tend to destabilize or synchronize fluctuations.

Whether density dependence is strong enough to regulate populations has been debated for decades; the answer likely depends on the species and timescale. It is not safe to assume every population is regulated near a fixed carrying capacity.

## Allee effects and critical thresholds

At low density, some populations suffer **Allee effects**: reduced per-capita fitness because mates are scarce, group defence fails, or cooperative behaviours break down. Classic candidates include colonial seabirds, some ungulates, and social insects. Below a critical threshold, a population may enter a downward spiral it cannot escape — an extinction vortex. Conservation biology uses Allee-effect models to estimate minimum viable population sizes, though such estimates are uncertain and model-dependent.

## Age structure and population momentum

The **age (or stage) distribution** — the proportion of individuals in each age class — strongly affects future growth even when vital rates stay constant. A population of many young individuals will grow for decades even if fertility later falls ("population momentum"); a population of mostly old individuals will decline. This is why human demographers and wildlife ecologists alike treat age structure as a leading indicator of population trajectories.

Many animals are better described by **stage structure** than age: an insect may have larval instars, a tortoise grows indefinitely, a perennial plant cycles stages. Matrix (Leslie/Lefkovitch) population models handle stage-structured populations and are widely used in conservation viability analysis.

## Population viability analysis (PVA)

PVA combines demographic models with estimates of environmental and demographic stochasticity to estimate extinction risk over a specified horizon. Results depend heavily on assumptions — catastrophes, correlation between vital rates, and carrying capacity — and should be treated as scenarios rather than predictions.

## Spatial scale and metapopulations

A single "population" in the strict sense is rare in nature; most species consist of spatially separated local populations linked by limited dispersal. This metapopulation structure — the subject of the next document — means that local extinction can be offset by recolonization, and that regional persistence depends on the balance of extinction and colonization rates.

## References

- Begon, M., Townsend, C. R., & Harper, J. L. (2006). *Ecology: From Individuals to Ecosystems*. 4th ed. Blackwell Publishing.
- Ricklefs, R. E., & Miller, G. L. (2014). *Ecology*. 5th ed. W. H. Freeman.
- Caswell, H. (2001). *Matrix Population Models: Construction, Analysis, and Interpretation*. 2nd ed. Sinauer Associates.
- Krebs, C. J. (1994). *Ecology: The Experimental Analysis of Distribution and Abundance*. 4th ed. HarperCollins.
- Pearl, R. (1928). *The Rate of Living*. Alfred A. Knopf.
