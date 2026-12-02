---
title: Relationship Records — Oak Forest Ecosystem Functions
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: oak_forest_ecosystem
biological_scale: ecosystem
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/oak_forest_ecosystem.md
---

# Oak Forest Ecosystem Functions

This cluster records the relationships of oak-dominated forests (Fagaceae, genus *Quercus*, ~400–500 species globally) — among the most ecologically and economically important temperate forest trees, supporting biodiversity, carbon storage, and human uses. Oaks are deciduous or evergreen trees and shrubs distributed across northern temperate regions and into tropical highlands.

## Taxonomy and distribution

### R-oak-01
- **Subject:** taxon:Quercus
- **Relationship:** BELONGS_TO
- **Object:** family:Fagaceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Fagaceae in Fagales)
- **Confidence:** high
- **Notes:** *Quercus* is among the largest tree genera, with estimates ~400–500 species (varies by authority).

### R-oak-02
- **Subject:** taxon:Fagaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Fagales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-oak-03
- **Subject:** taxon:Quercus
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:northern_temperate_regions_and_tropical_highlands
- **Qualifiers:** diversity_centers=East_Asia_(China)_and_North_America; also_Europe,_Mediterranean,_tropical_mountains
- **Evidence:** observational
- **Source:** POWO distribution; oak biogeography literature
- **Confidence:** high

## Ecosystem functions

### R-oak-04
- **Subject:** taxon:Quercus
- **Relationship:** DOMINATES
- **Object:** habitat:temperate_deciduous_and_mixed_forests
- **Qualifiers:** role=canopy_dominant_in_many_temperate_forests; supports_high_biodiversity
- **Evidence:** observational
- **Source:** forest ecology literature; corpus `10_plant_ecology/biomes`
- **Confidence:** high

### R-oak-05
- **Subject:** taxon:Quercus
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna:high_biodiversity (insects,_birds,_mammals,_fungi)
- **Qualifiers:** support=acorns_feed_wildlife,_leaves_support_insect_communities,_dead_wood_for_saproxylic_species
- **Evidence:** observational
- **Source:** forest biodiversity literature
- **Confidence:** high
- **Notes:** Oaks support more Lepidoptera species than many other temperate trees — critical for bird food webs.

### R-oak-06
- **Subject:** taxon:Quercus
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:carbon_sequestration_and_storage
- **Qualifiers:** contribution=major_carbon_store_in_temperate_forests; long-lived_and_large_biomass
- **Evidence:** observational + modeling
- **Source:** forest carbon literature
- **Confidence:** high

### R-oak-07
- **Subject:** taxon:Quercus
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_cycling_and_soil_formation
- **Qualifiers:** mechanism=leaf_litter_decomposition,_mycorrhizal_associations,_acorn_and_leaf_detritus
- **Evidence:** observational
- **Source:** forest nutrient cycling literature
- **Confidence:** high

## Reproduction and regeneration

### R-oak-08
- **Subject:** taxon:Quercus
- **Relationship:** HAS_TRAIT
- **Object:** trait:masting
- **Qualifiers:** pattern=irregular_bumper_crops_of_acorns; mechanism=resource_allocation_and_pollination_synchronization
- **Evidence:** observational
- **Source:** masting literature
- **Confidence:** high

### R-oak-09
- **Subject:** taxon:Quercus
- **Relationship:** HAS_TRAIT
- **Object:** trait:monoecious_reproduction
- **Qualifiers:** structure=separate_male_and_female_flowers_on_same_plant; wind_pollinated
- **Evidence:** observational
- **Source:** oak reproductive biology literature
- **Confidence:** high

### R-oak-10
- **Subject:** taxon:Quercus
- **Relationship:** DISPERSED_BY
- **Object:** fauna:mammals_and_birds (acorn dispersers)
- **Qualifiers:** mechanism=cache_recovery_and_gut_passage; squirrels,_jays,_deer
- **Evidence:** observational
- **Source:** oak dispersal literature
- **Confidence:** high

### R-oak-11
- **Subject:** taxon:Quercus
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:ECM_fungi
- **Qualifiers:** association=ectomycorrhizal_dominant; partners_include_basidiomycetes_and_ascomycetes
- **Evidence:** direct-experimental
- **Source:** ECM literature; corpus `10_plant_ecology/microbiome`
- **Confidence:** high

## Human uses and threats

### R-oak-12
- **Subject:** taxon:Quercus
- **Relationship:** USED_FOR
- **Object:** use:multiple (timber,_cork,_tannin,_firewood,_acorns_as_food)
- **Qualifiers:** evidence_level=established_agronomic; examples=white_oak_timber,_cork_oak_(Q._suber),_tannin_from_bark
- **Evidence:** observational
- **Source:** forestry literature; `15_horticulture_and_forestry`
- **Confidence:** high

### R-oak-13
- **Subject:** taxon:Quercus
- **Relationship:** THREATENED_BY
- **Object:** process:oak_decline_and_pathogens
- **Qualifiers:** threats=oak_wilt_(Ceratocystis),_sudden_oak_death,_invasive_insects,_climate_stress
- **Evidence:** observational
- **Source:** forest pathology literature; `13_plant_pathology`
- **Confidence:** high

### R-oak-14
- **Subject:** taxon:Quercus
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_fragmentation
- **Qualifiers:** context=temperate_forest_conversion,_urbanization
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** high

## Comparisons and ecosystem services

### R-oak-15
- **Subject:** taxon:Quercus
- **Relationship:** INTERACTS_WITH
- **Object:** process:forest_ecosystem_services
- **Qualifiers:** services=carbon_storage,_water_regulation,_biodiversity_support,_recreation,_timber
- **Evidence:** observational
- **Source:** ecosystem services literature
- **Confidence:** high

### R-oak-16
- **Subject:** taxon:Quercus
- **Relationship:** HAS_TRAIT
- **Object:** trait:ecological_resilience_and_regeneration
- **Qualifiers:** mechanisms=sprouting_from_stump_or_root_collar,_fire_adapted_in_some_species,_long_lived
- **Evidence:** observational
- **Source:** oak ecology literature
- **Confidence:** high

## Linked corpus documents

- `10_plant_ecology/` — temperate forest ecosystems
- `15_horticulture_and_forestry/` — oak management and timber
- `17_conservation/` — oak decline, forest conservation
- `13_plant_pathology/` — oak diseases
- `18_plant_geography/` — temperate forest biogeography
