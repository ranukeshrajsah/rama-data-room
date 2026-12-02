---
title: Trait, Functional, and Life-History Databases for Animal Research
corpus_id: animals
domain: 32_datasets_and_catalogues
subdomain: databases
topic: trait-databases
document_type: dataset
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/32_datasets_and_catalogues/trait_and_functional_databases.md
---

# Trait, Functional, and Life-History Databases for Animal Research

Trait databases compile measurements of biological characteristics — body size, diet, longevity, reproductive rates, metabolic rates — across species, enabling comparative analyses at scales impossible from primary literature alone. This document describes the major databases and their appropriate uses.

## Major trait databases

### AnimalTraits (formerly Amniote Database)

- **Scope**: ~36,000+ species of amphibians, reptiles, birds, and mammals.
- **Content**: body mass, clutch/litter size, age at maturity, lifespan, metabolic rates, thermal physiology, and ecological traits.
- **Strengths**: comprehensive coverage of amniotes; includes literature-sourced data with source citations.
- **Limitations**: data heterogeneity — measurements come from diverse studies with different methods; trait values may be means, maxima, or estimates; geographic coverage is biased toward well-studied regions.
- **Access**: <https://animaltraits.org>.

### PanTHERIA

- **Scope**: ~5,400 mammal species.
- **Content**: body mass, diet, locomotion, activity cycle, sociality, gestation length, litter size, longevity.
- **Strengths**: curated, peer-reviewed compilation; widely used in macroecology and life-history theory.
- **Limitations**: publication date (~2009) means data are dated; missing data imputed for some traits; not continuously updated.
- **Access**: <https://esapubs.org/archive/ecol/E090/184>.

### COMADRE

- **Scope**: ~2,900 animal species (mostly vertebrates and some invertebrates).
- **Content**: demographic rates — age-specific survival, fecundity, population growth rates — compiled from published life tables.
- **Strengths**: the primary source for comparative demography and population viability analyses; includes matrix population models.
- **Limitations**: taxonomic coverage is biased toward species of conservation or economic interest; demographic rates are context-specific.
- **Access**: <https://compadre-db.org>.

### AmphiBIO / amphibian trait databases

- **Scope**: amphibian life-history traits (clutch size, development mode, body size, habitat).
- **Content**: reproductive mode (aquatic vs. terrestrial eggs), larval period, metamorphosis timing.
- **Use**: comparative analyses of amphibian life-history evolution and conservation.

### FishBase and SeaLifeBase

- **Scope**: ~35,000+ fish species (FishBase) and marine species (SeaLifeBase).
- **Content**: taxonomy, distribution, ecology, physiology, life history, fisheries data, and human-use information.
- **Strengths**: enormous coverage; maintained by an international network; includes common names in many languages.
- **Limitations**: data quality varies by species; commercial importance drives coverage; not all traits are measured.
- **Access**: <https://www.fishbase.org>, <https://www.sealifebase.org>.

### OBIS-ENV-DATA and environmental association data

- **Scope**: environmental data associated with marine species occurrences.
- **Content**: temperature, salinity, depth, substrate associated with occurrence records.
- **Use**: niche modelling, physiological tolerance estimation.

### EltonTraits 1.0

- **Scope**: ~3,000 bird and mammal species.
- **Content**: trophic level, body mass, diet breadth, trophic interactions.
- **Use**: food web ecology, trait-based community ecology.

### GloBIAD / diet databases

- **Scope**: predator–prey interactions from literature.
- **Content**: who eats whom, diet composition, trophic interactions.
- **Use**: food web reconstruction, trophic network analysis.

### TRY (plant traits) — contextual

While primarily a plant database, TRY includes some animal-mediated traits (pollination syndromes, seed dispersal). Mentioned here for cross-corpus linkage only.

## Functional trait databases

### Coral trait database

- **Scope**: ~800 scleractinian coral species.
- **Content**: colony morphology, growth rate, skeletal density, bleaching susceptibility, depth range.
- **Use**: coral reef ecology and conservation.

### Seabird trait databases

- Various regional and global compilations of seabird life-history traits (clutch size, fledging period, foraging range, diving depth).

### Insect trait databases

- **Scope**: selected insect orders (e.g., bees, ants, beetles).
- **Content**: body size, flight period, diet, sociality, thermal tolerance.
- **Use**: pollinator ecology, insect decline studies.

## How to use trait databases

### Data quality assessment

- **Source diversity**: check how many independent studies contribute each value.
- **Measurement consistency**: traits measured differently across studies (e.g., body mass: live weight vs. preserved weight vs. skull length).
- **Geographic coverage**: trait values may vary geographically; check if data are global or regional.
- **Taxonomic resolution**: check whether data are species-level or genus-level averages.
- **Missing data**: many traits are missing for many species; imputation methods exist but introduce uncertainty.

### Appropriate analyses

- **Comparative methods**: use phylogenetic comparative methods to account for shared ancestry.
- **Trait–environment relationships**: link traits to environmental data for niche modelling.
- **Functional diversity**: calculate functional diversity indices for communities.
- **Life-history theory**: test predictions about trade-offs (e.g., reproduction vs. survival).

### Common pitfalls

- **Garbage in, garbage out**: trait databases inherit errors from primary literature.
- **Ecological fallacy**: species-level traits may not represent population-level variation.
- **Imputation uncertainty**: imputed values should be treated as estimates with uncertainty.
- **Temporal mismatch**: trait data may be old; species traits can evolve.
- **Publication bias**: well-studied species have more data; rare species are underrepresented.

## Integration with other data

- Link trait data to phylogenies for comparative analyses.
- Link to occurrence data (GBIF) for distribution modelling.
- Link to genomic data for genotype–phenotype studies.
- Link to conservation status (IUCN) for threat analysis.

## References

- Myhrvold, N. P., et al. (2015). An amniote life-history database to perform comparative analyses with birds, mammals, and reptiles. *Ecology*, 96(12), 3109.
- Jones, K. E., et al. (2009). PanTHERIA: a species-level database of life history, ecology, and geography of extant and recently extinct mammals. *Ecology*, 90(9), 2648–2648.
- Salguero-Gómez, R., et al. (2015). COMADRE: a global data repository of animal demography. *Journal of Animal Ecology*, 85(3), 589–597.
- Froese, R., & Pauly, D. (Eds.). FishBase. <https://www.fishbase.org>.
- Shackleton, S. A., et al. (2019). The EltonTraits 1.0 dataset. *Scientific Data*, 6, 178.
