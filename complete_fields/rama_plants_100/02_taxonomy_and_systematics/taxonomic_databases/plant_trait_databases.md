---
title: Plant Trait Databases — TRY, BIEN, and Functional Trait Data
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: taxonomic_databases
topic: plant_trait_databases
document_type: dataset
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/taxonomic_databases/plant_trait_databases.md
---

**Plant trait databases** compile measurements of functional traits — leaf area, specific leaf area, wood density, seed mass, plant height, photosynthetic pathway — for thousands of species. Trait data link taxonomy to ecology, enabling functional ecology, ecosystem modeling, and trait-based conservation. This document describes the major trait databases, their coverage, and their applications; see `gbif_and_occurrence_data.md`, `powo_wfo_ipni_overview.md`, and `taxonomic_database_integration.md`.

## Major Trait Databases

### TRY Database

**TRY** (try-db.org) is the largest global plant trait database, compiling trait data from hundreds of published datasets. It includes traits such as:

- **Leaf traits**: leaf area, specific leaf area (SLA), leaf dry matter content (LDMC), leaf nitrogen and phosphorus content.
- **Wood traits**: wood density, vessel diameter, fiber length.
- **Seed traits**: seed mass, seed number, dispersal type.
- **Whole-plant traits**: plant height, growth form, lifespan, clonality.
- **Reproductive traits**: flower size, flowering time, pollination type.
- **Physiological traits**: photosynthetic rate, dark respiration, water use efficiency.

TRY covers tens of thousands of species and millions of trait measurements; data are contributed by researchers and are traceable to publications.

### BIEN (Botanical Information and Ecology Network)

**BIEN** (bien.nceas.ucsb.edu) integrates trait data with occurrence and phylogenetic data, providing a unified platform for trait-based ecology. It links TRY trait data to GBIF occurrence records and phylogenetic trees, enabling analyses of trait evolution, community assembly, and ecosystem function.

### Other Trait Databases

- **LEDA Traitbase**: European trait database covering thousands of species.
- **GLOPNET**: global plant trait network for specific traits.
- **BETYdb**: bioenergy crop traits.
- **Cyclic Nutrient Database**: plant nutrient cycling traits.
- **National databases**: e.g. the Australian National Trait Network, the LEDA database.

## Trait Categories and Their Significance

### Leaf Traits

- **Specific leaf area (SLA)**: leaf area per unit dry mass — a key trait for resource acquisition strategy; high SLA = fast growth, low SLA = stress tolerance.
- **Leaf dry matter content (LDMC)**: dry mass per unit fresh mass — indicates tissue density and defense investment.
- **Leaf nitrogen and phosphorus**: nutrient content — links to photosynthetic capacity and growth rate.
- **Leaf area and shape**: size and morphology — affects light capture and water loss.

### Wood Traits

- **Wood density**: mass per unit volume — affects growth rate, mechanical support, and drought tolerance.
- **Vessel diameter**: water transport efficiency vs. safety — affects drought resistance.
- **Fiber traits**: mechanical properties and defense.

### Seed Traits

- **Seed mass**: affects dispersal, establishment, and competitive ability.
- **Seed number**: reproductive output.
- **Dispersal type**: wind, animal, water, or self-dispersal — affects colonization ability.

### Whole-Plant Traits

- **Plant height**: competitive ability and resource acquisition.
- **Growth form**: tree, shrub, herb, grass — affects ecosystem function.
- **Lifespan**: annual, biennial, perennial — affects life-history strategy.
- **Clonality**: ability to reproduce vegetatively — affects persistence and spread.

## Applications

### Functional Ecology

Trait data enable:

- **Community assembly analysis**: how traits determine species coexistence.
- **Ecosystem function**: linking traits to productivity, nutrient cycling, and decomposition.
- **Trait-based ecology**: predicting ecosystem responses to environmental change.

### Evolutionary Biology

- **Trait evolution**: reconstructing ancestral states and rates of trait change.
- **Convergence**: identifying independent evolution of similar traits.
- **Trade-offs**: analyzing fundamental trade-offs between traits (e.g. growth vs. defense).

### Conservation

- **Trait-based conservation**: prioritizing species with rare or vulnerable traits.
- **Ecosystem services**: linking traits to ecosystem service provision.
- **Climate change**: predicting which species will be vulnerable based on traits.

## Data Quality and Limitations

- **Measurement standardization**: traits must be measured consistently; different methods can produce different values.
- **Intraspecific variation**: traits vary within species across environments; databases often report means or ranges.
- **Coverage bias**: well-studied groups (temperate trees, crops) are over-represented; tropical and non-vascular plants are under-represented.
- **Taxonomic resolution**: traits may be recorded at genus or family level when species-level data are unavailable.
- **Data provenance**: users must check the original source for measurement methods and conditions.

## Integration with Other Data

Trait databases are most powerful when integrated with:

- **Occurrence data** (GBIF): linking traits to distributions.
- **Phylogenies** (Open Tree of Life, TimeTree): analyzing trait evolution.
- **Environmental data**: linking traits to climate and soil.
- **Genomic data**: linking traits to genes and pathways.

## Using Trait Data in Analysis

Trait data are most powerful when combined with other data types:

- **Occurrence + traits**: link traits to distributions for species distribution modeling.
- **Traits + phylogeny**: analyze trait evolution and convergence.
- **Traits + environment**: link traits to climate and soil for ecological analysis.
- **Traits + genomics**: link traits to genes and pathways for functional genomics.

The TRY database provides an R package (`rtry`) and web interface for accessing trait data; BIEN provides integrated trait-occurrence-phylogeny data.

## Trait Data Standards

Trait data must be standardized for comparability:

- **Measurement protocols**: traits must be measured consistently; different methods can produce different values.
- **Units**: traits must use standard units (e.g. SLA in mm²/mg, wood density in g/cm³).
- **Context**: traits vary with environment; databases should record measurement conditions.
- **Provenance**: data must be traceable to original publications.

Standardization is essential for trait-based ecology; the TRY database has developed protocols for trait measurement.

## Trait Databases in Practice

Trait databases are used in many contexts:

- **Functional ecology**: analyzing community assembly and ecosystem function.
- **Evolutionary biology**: reconstructing ancestral states and rates of trait change.
- **Conservation**: prioritizing species with rare or vulnerable traits.
- **Climate change**: predicting which species will be vulnerable based on traits.
- **Agriculture**: selecting crops with desirable traits.

Trait databases are essential for trait-based ecology and conservation; they link taxonomy to function.

## Trait Databases and Functional Ecology

Trait databases enable functional ecology:

- **Community assembly**: traits determine species coexistence.
- **Ecosystem function**: traits link to productivity and nutrient cycling.
- **Trait-based ecology**: predicting ecosystem responses to environmental change.
- **Conservation**: prioritizing species with rare or vulnerable traits.

Trait databases are essential for trait-based ecology and conservation.

## Trait Data and Conservation

Trait data inform conservation:

- **Trait-based prioritization**: species with rare or vulnerable traits are prioritized.
- **Ecosystem services**: traits link to ecosystem service provision.
- **Climate change vulnerability**: traits predict vulnerability to environmental change.
- **Restoration**: traits guide selection of species for restoration projects.

Trait databases are essential for trait-based conservation; they link taxonomy to function and vulnerability.

## References

- Kattge, J., et al. "TRY – a global database of plant traits." *Global Change Biology* 17(9): 2905–2935, 2011.
- Kattge, J., et al. "TRY plant trait database – enhanced coverage and open access." *Database* 2020: baaa010, 2020.
- Enquist, B. J., et al. "The BIEN phytosociological database: a new resource for vegetation analysis." *Methods in Ecology and Evolution* 7(10): 1251–1256, 2016.
- Westoby, M., et al. "Plant ecological strategies: some leading dimensions of variation between species." *Annual Review of Ecology and Systematics* 33: 125–159, 2002.
- Reich, P. B. "The world-wide fast–slow plant economics spectrum: a traits manifesto." *Journal of Ecology* 102(2): 275–301, 2014.
