---
title: Relationship Records — Salt Marsh Grasses and Spartina
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: saltmarsh_spartina
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/saltmarsh_spartina.md
---

# Salt Marsh Grasses and Spartina

This cluster records relationships of **Spartina** (cordgrasses, family Poaceae) — the dominant grasses of salt marshes worldwide — and related salt marsh vegetation. *Spartina alterniflora* is the foundation species of Atlantic coast salt marshes in North America; *Spartina anglica* is a famous invasive hybrid in Europe and elsewhere. Spartina species engineer entire ecosystems, stabilize sediments, and provide critical habitat.

## Taxonomic placement

### R-spart-01
- **Subject:** taxon:Spartina
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** rank=genus; note=~15-20_species_estimates_vary; halophytic_grasses; global_distribution_in_salt_marshes
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Poaceae taxonomy
- **Confidence:** high

### R-spart-02
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** BELONGS_TO
- **Object:** taxon:Spartina
- **Qualifiers:** rank=species; note=dominant_species_of_Atlantic_coast_salt_marshes_in_North_America
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-spart-03
- **Subject:** taxon:Spartina anglica
- **Relationship:** BELONGS_TO
- **Object:** taxon:Spartina
- **Qualifiers:** rank=species; note=famous_invasive_allopolyploid_hybrid_(S._maritima_×_S._alterniflora); spread_globally
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Spartina invasion literature
- **Confidence:** high

## Salt tolerance and adaptation

### R-spart-04
- **Subject:** taxon:Spartina spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_tolerance_and_exclusion
- **Qualifiers:** mechanism=roots_exclude_most_salt; leaves_have_salt glands_or_accumulate_salt_in_tissues; some_species_tolerate_periodic_inundation_by_salt_water
- **Evidence:** direct-experimental
- **Source:** Spartina physiology literature
- **Confidence:** high

### R-spart-05
- **Subject:** taxon:Spartina spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:aerenchyma_tissue_for_gas_exchange_in_waterlogged_soils
- **Qualifiers:** structure=roots_and_rhizomes_have_aerenchyma_(air_channels); enables_gas_exchange_in_anaerobic_waterlogged_muds; critical_for_survival_in_salt_marsh_environment
- **Evidence:** direct-experimental
- **Source:** Spartina anatomy literature
- **Confidence:** high

### R-spart-06
- **Subject:** taxon:Spartina spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:rhizomatous_growth_and_vegetative_spread
- **Qualifiers:** mechanism=extensive_rhizome_systems_allow_vegetative_spread; clones_can_persist_for_decades; clonal_integration_aids_resource_sharing
- **Evidence:** direct-experimental
- **Source:** Spartina ecology literature
- **Confidence:** high

## Ecosystem engineering

### R-spart-07
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:sediment_accumulation_and_shoreline_stabilization
- **Qualifiers:** mechanism=dense_stands_trap_sediment_and_reduce_wave_energy; build_up_mudflats_and_create_salt_marsh_platforms; protect_coastlines_from_erosion
- **Evidence:** observational
- **Source:** salt marsh ecology literature
- **Confidence:** high

### R-spart-08
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna:fish_crustaceans_birds_and_invertebrates
- **Qualifiers:** mechanism=salt_marsh_provides_nursery_habitat_for_fish_and_crustaceans; food_and_cover_for_birds; detritus_from_Spartina_is_base_of_food_web
- **Evidence:** observational
- **Source:** salt marsh ecology literature
- **Confidence:** high

### R-spart-09
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:carbon_sequestration
- **Qualifiers:** mechanism=salt_marsh_soils_store_large_amounts_of_carbon; Spartina_production_and_burial_contribute_to_blue_carbon_stocks
- **Evidence:** observational
- **Source:** salt marsh carbon literature
- **Confidence:** high

## Invasive species impacts

### R-spart-10
- **Subject:** taxon:Spartina anglica
- **Relationship:** INVASIVE_IN
- **Object:** place:Europe_China_Korea_and_other_regions
- **Qualifiers:** impact=allopolyploid_hybrid_spread_aggressively; outcompetes_native_marsh_plants; changes_sediment_dynamics_and_biodiversity; management=difficult
- **Evidence:** observational
- **Source:** Spartina invasion literature
- **Confidence:** high
- **Notes:** Spartina anglica is one of the most successful plant invasions in history — a sterile hybrid that spread globally via vegetative propagation.

### R-spart-11
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** INVASIVE_IN
- **Object:** place:Pacific_coast_of_North_America_and_China
- **Qualifiers:** impact=introduced_to_Pacific_coast_where_it_changes_tidal_flat_dynamics; in_China_introduced_for_coastal_protection_but_spread_aggressively
- **Evidence:** observational
- **Source:** Spartina invasion literature
- **Confidence:** high

## Reproduction and genetics

### R-spart-12
- **Subject:** taxon:Spartina anglica
- **Relationship:** HAS_TRAIT
- **Object:** trait:allopolyploid_sterility_and_vegetative_spread
- **Qualifiers:** mechanism=allopolyploid_hybrid_is_sterile; spreads_exclusively_by_vegetative_propagation; clonal_spread_can_cover_large_areas
- **Evidence:** direct-experimental
- **Source:** Spartina genetics literature
- **Confidence:** high

### R-spart-13
- **Subject:** taxon:Spartina spp.
- **Relationship:** POLLINATED_BY
- **Object:** process:wind_pollination
- **Qualifiers:** mechanism=grass_flowers_are_wind-pollinated; large_spikes_produce_abundant_pollen; cross-pollination_common
- **Evidence:** observational
- **Source:** grass pollination literature
- **Confidence:** high

## Distribution and ecology

### R-spart-14
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** GROWS_IN
- **Object:** habitat:Atlantic_coast_salt_marshes_of_North_America
- **Qualifiers:** range=Atlantic_coast_from_Canada_to_Florida; habitat=intertidal_salt_marshes_and_mudflats; dominant_foundation_species
- **Evidence:** observational
- **Source:** salt marsh ecology literature
- **Confidence:** high

### R-spart-15
- **Subject:** taxon:Spartina spp.
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:salt_marshes_globally
- **Qualifiers:** range=worldwide_in_salt_marshes_and_coastal_wetlands; some_species_have_limited_ranges; Spartina_is_cosmopolitan_genus
- **Evidence:** observational
- **Source:** Spartina distribution literature
- **Confidence:** high

## Uses and management

### R-spart-16
- **Subject:** taxon:Spartina spp.
- **Relationship:** USED_FOR
- **Object:** use:coastal_protection_and_erosion_control
- **Qualifiers:** evidence_level=established_agronomic; note=used_for_shoreline_stabilization_and_coastal_engineering; also_used_for_bioenergy_research
- **Evidence:** observational
- **Source:** Spartina uses literature
- **Confidence:** high

### R-spart-17
- **Subject:** taxon:Spartina alterniflora
- **Relationship:** THREATENED_BY
- **Object:** process:sea_level_rise_and_habitat_squeeze
- **Qualifiers:** drivers=rising_sea_levels_may_drown_marshes; landward_migration_blocked_by_development; marsh_erosion_in_some_regions
- **Evidence:** observational
- **Source:** salt marsh climate change literature
- **Confidence:** high

## Linked corpus documents

- `halophyte_saline_specialists.md` — salt tolerance
- `mangrove_species_zonation.md` — coastal ecosystems
- `ecosystem_engineers_dune_saltmarsh.md` — ecosystem engineers
- `10_plant_ecology/` — salt marsh ecology
- `invasive_plants_examples.md` — invasive species
- `11_plant_adaptations/` — salt tolerance adaptations
