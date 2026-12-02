---
title: Relationship Records — Mangrove Blue Carbon and Ecosystem Services
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mangrove_blue_carbon
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mangrove_blue_carbon.md
---

# Mangrove Blue Carbon and Ecosystem Services

This cluster records the relationships of mangrove forests as **blue carbon** ecosystems — coastal wetlands that sequester and store large amounts of carbon in biomass and especially in waterlogged soils — plus their broader ecosystem services (coastal protection, fisheries nurseries, biodiversity). This complements the morphological (`mangrove_aerial_roots.md`) and zonation (`mangrove_species_zonation.md`) records.

## Blue carbon function

### R-bluecarbon-01
- **Subject:** taxon:mangroves
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:carbon_sequestration_and_storage
- **Qualifiers:** note=mangroves_store_carbon_in_biomass_and_waterlogged_soils; soils_can_store_carbon_for_millennia; see `oak_forest_ecosystem.md`,_`seagrass_meadow.md`
- **Evidence:** observational + model-based-inference
- **Source:** blue carbon literature (Donato et al. 2011; Alongi)
- **Confidence:** high

### R-bluecarbon-02
- **Subject:** taxon:mangroves
- **Relationship:** HAS_TRAIT
- **Object:** trait:waterlogged_anoxic_soils
- **Qualifiers:** note=tides_keep_soils_waterlogged_and_oxygen-poor,_slowing_decomposition_and_preserving_carbon; key_to_blue_carbon_function
- **Evidence:** comparative
- **Source:** mangrove biogeochemistry literature
- **Confidence:** high

### R-bluecarbon-03
- **Subject:** process:mangrove_blue_carbon
- **Relationship:** HAS_TRAIT
- **Object:** trait:high_carbon_density_per_area
- **Qualifiers:** note=mangroves_sequester_carbon_at_rates_among_highest_of_any_ecosystem; per-unit-area_carbon_storage_exceeds_most_terrestrial_forests
- **Evidence:** observational
- **Source:** blue carbon literature
- **Confidence:** high

## Other ecosystem services

### R-bluecarbon-04
- **Subject:** taxon:mangroves
- **Relationship:** HAS_TRAIT
- **Object:** trait:coastal_protection
- **Qualifiers:** note=root_systems_and_canopy_buffer_storm_surge_and_wave_energy; protect_coastal_communities_and_infrastructure
- **Evidence:** observational
- **Source:** mangrove ecosystem services literature
- **Confidence:** high

### R-bluecarbon-05
- **Subject:** taxon:mangroves
- **Relationship:** HAS_TRAIT
- **Object:** trait:fisheries_nursery
- **Qualifiers:** note=mangrove_roots_and_detritus_support_fish_and_invertebrate_nurseries; important_for_nearshore_fisheries
- **Evidence:** observational
- **Source:** mangrove fisheries literature
- **Confidence:** high

### R-bluecarbon-06
- **Subject:** taxon:mangroves
- **Relationship:** DOMINATES
- **Object:** biome:tropical_coastal_wetlands
- **Qualifiers:** note=mangroves_define_tropical_coastal_wetland_ecosystems; see `mangrove_species_zonation.md`
- **Evidence:** observational
- **Source:** mangrove ecology literature
- **Confidence:** high

## Threats and conservation

### R-bluecarbon-07
- **Subject:** taxon:mangroves
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation_and_aquaculture_conversion
- **Qualifiers:** threats=shrimp_farming,_coastal_development,_logging; note=mangrove_loss_releases_stored_carbon_and_reduces_services
- **Evidence:** observational
- **Source:** mangrove conservation literature
- **Confidence:** high

### R-bluecarbon-08
- **Subject:** taxon:mangroves
- **Relationship:** THREATENED_BY
- **Object:** process:sea_level_rise
- **Qualifiers:** note=mangroves_can_migrate_landward_if_space_available_but_coastal_development_limits_migration; see `mangrove_aerial_roots.md`
- **Evidence:** observational
- **Source:** climate change literature
- **Confidence:** high

### R-bluecarbon-09
- **Subject:** process:mangrove_blue_carbon
- **Relationship:** HAS_TRAIT
- **Object:** trait:restoration_potential
- **Qualifiers:** note=mangrove_restoration_is_a_nature-based_climate_solution; carbon_sequestration_and_biodiversity_benefits
- **Evidence:** observational
- **Source:** restoration ecology literature
- **Confidence:** high

## Linked corpus documents

- `mangrove_aerial_roots.md` — mangrove adaptations
- `mangrove_species_zonation.md` — mangrove genera
- `seagrass_meadow.md` — blue carbon comparison
- `17_conservation/` — mangrove conservation
- `10_plant_ecology/` — coastal ecosystems
