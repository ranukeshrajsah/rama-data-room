---
title: Metapopulations and Animal Dispersal
corpus_id: animals
domain: 11_animal_ecology
subdomain: population_ecology
topic: metapopulations-dispersion
document_type: foundations
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: Hanski 1999; Begon, Townsend & Harper 2006; Clobert et al. 2012
corpus_path: complete_fields/rama_animals_100/11_animal_ecology/population_ecology/metapopulations_and_dispersion.md
---

Most animal populations are not single, uniformly mixed units but are spatially subdivided: a network of local populations occupying patches of suitable habitat, separated by less suitable or hostile matrix. The **metapopulation** framework describes how local extinctions and recolonizations interact to determine regional persistence. This document covers metapopulation theory, source–sink dynamics, and the dispersal biology that links them.

## The metapopulation concept

The term was formalized by Levins (1969), who modelled a species' occupancy of habitat patches with three processes:

- **Extinction (e)**: local populations disappear stochastically or because habitat quality falls below a threshold.
- **Colonization (c)**: individuals disperse and found new populations in empty patches.
- **Rescue effect**: immigration from nearby populations can prevent extinction of a declining local population.

Levins' simple model predicts that the fraction of occupied patches at equilibrium depends on the ratio of colonization to extinction rates: *p* ≈ 1 − e/c (for the simplest formulation). In real systems, extinction and colonization rates depend on patch size, isolation, and quality, producing complex dynamics.

## Patch dynamics in practice

Classic empirical support comes from systems where patches are discrete and well-defined:

- **Glacier Bay seaweeds and sessile invertebrates**: classic early metapopulation studies, though the animals themselves are often sedentary and their "populations" are really demographic shadows of larval dispersal.
- **Butterflies in fragmented meadows**: Hanski's work on the Glanville fritillary (*Melitaea cinxia*) in the Åland Islands of Finland is the canonical animal metapopulation study. Hundreds of small meadows support local populations; extinction–colonization dynamics are measurable over annual generations, and the species persists regionally despite frequent local extinctions.
- **Pikas and marmots**: montane mammals occupying discrete talus patches, with dispersal across unsuitable valley matrix.
- **Desert rodents**: kangaroo rats and pocket mice in isolated dune or shrub patches.
- **Freshwater fish**: stream fish in isolated headwater pools separated by reaches they cannot cross.

In each case, the "patch" is defined by habitat suitability, not by political or survey boundaries — an important methodological point.

## Source–sink dynamics

Pulliam (1988) distinguished patch types by net demographic performance:

- **Source patches**: births exceed deaths; populations produce surplus individuals that emigrate.
- **Sink patches**: deaths exceed births; populations persist only because of continued immigration.

Sinks can be entirely unsuitable for long-term persistence but still occupied because dispersal from sources continually replenishes them. The ecological consequences are significant: a species' range may include large areas of sink habitat where populations are ecologically "dead" without immigration. Sink populations can mask regional decline and complicate conservation assessments — protecting only occupied habitat may fail if sources are lost.

Source–sink structure is often inferred rather than directly measured; distinguishing a sink from a merely fluctuating source requires multi-year demographic data. Some patches switch roles between years as conditions change.

## Dispersal: the connecting process

Dispersal — movement of individuals away from their natal site — determines both colonization rates and gene flow between local populations. It is usually measured as:

- **Emigration rate**: fraction leaving a patch.
- **Immigration rate**: fraction arriving in a patch.
- **Dispersal distance**: how far individuals move.

### Dispersal strategies

- **Philopatry**: many birds and mammals return to their natal area to breed. This creates strong local adaptation but makes populations vulnerable if natal habitat is lost.
- **Nomadism**: some desert rodents, Arctic foxes, and seabirds track resources across vast areas. Nomads can cover enormous distances but depend on the continued existence of resources somewhere.
- **Partial migration**: some populations split into resident and migratory fractions (common in birds, some mammals). The balance can shift with conditions and has genetic and ecological implications.
- **Irruptions**: boom-and-bust species (snowshoe hares, lemmings, some rodent and bird species) undergo periodic range-wide eruptions when resources allow. Irruptive dynamics can synchronize populations over large areas.

### Costs and benefits of dispersal

Dispersal is costly: energy expenditure, predation risk during movement, and the risk of landing in unsuitable habitat. The evolution of dispersal distance and propensity is a classic life-history trade-off: higher dispersal increases colonization ability but lowers reproductive investment in the natal patch. Dispersal ability correlates with body size, wing morphology, and life history — small, short-lived species often disperse widely (many insects disperse hundreds of kilometres), while large, long-lived species are more sedentary.

## Conservation implications

Metapopulation thinking transformed conservation biology:

- **Reserve design**: habitat fragments should be large enough to support viable local populations and close enough to permit dispersal. The "SLOSS" debate (single large vs several small reserves) maps directly onto metapopulation trade-offs.
- **Corridors**: connecting habitat patches can restore dispersal and rescue effect. Corridor effectiveness is debated and species-specific — a corridor that works for a butterfly may be useless for a wolf.
- **Genetic rescue**: immigration can restore genetic diversity in inbred populations, but also risks swamping local adaptation or introducing maladapted alleles.
- **Connectivity vs isolation**: complete isolation can protect vulnerable species from predators or competitors, but also prevents recolonization after local extinction.

## Uncertainties and open questions

- The relative importance of dispersal limitation versus biotic interactions in structuring communities remains contested (see `niches_competition_and_community_assembly.md`).
- Most metapopulation models assume patch quality is binary (occupied or not); real habitat is continuous and patch quality varies within and between patches.
- Empirical estimates of dispersal rates are notoriously hard to obtain, especially for small animals. Mark-recapture, radio-tracking, and genetic methods each have biases.
- Whether metapopulation dynamics are as general as theory suggests — or whether most species are effectively panmictic at regional scales — remains an open empirical question.

## References

- Hanski, I. (1999). *Metapopulation Ecology*. Oxford University Press.
- Levins, R. (1969). Some demographic and genetic consequences of environmental heterogeneity for biological control. *Bulletin of the Entomological Society of America*, 15, 237–240.
- Pulliam, H. R. (1988). Sources, sinks, and population regulation. *American Naturalist*, 132, 652–661.
- Clobert, J., et al. (2012). *Dispersal Ecology and Evolution*. Oxford University Press.
- Hanski, I., et al. (1994). Metapopulation dynamics of an insect in fragmented landscapes. *Nature*, 367, 335–338.
- Lomolino, M. V., et al. (2016). *Biogeography*. 4th ed. Sinauer Associates. (For island and patch biogeography context.)
