---
title: "Relationship Records — Epiphytic Air Plants: Tillandsia"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/epiphyte_airplants_tillandsia.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: epiphyte_airplants_tillandsia
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Epiphytic Air Plants: Tillandsia

This cluster records relationships of **Tillandsia** (air plants, family Bromeliaceae) — ~650 species of epiphytic bromeliads that obtain water and nutrients primarily from the atmosphere via specialized trichomes. *Tillandsia usneoides* (Spanish moss) is a famous epiphyte of southeastern US live oaks. Tillandsia species range from atmospheric (no roots) to tank-forming epiphytes and are adapted to diverse light and moisture regimes.

## Taxonomic placement

### R-till-01
- **Subject:** taxon:Tillandsia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Bromeliaceae
- **Qualifiers:** rank=genus; note=~650_species_estimates_vary; largest_bromeliad_genus; epiphytic_and_terrestrial
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Bromeliaceae taxonomy
- **Confidence:** high

### R-till-02
- **Subject:** taxon:Bromeliaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Epiphytic adaptations

### R-till-03
- **Subject:** taxon:Tillandsia (atmospheric species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:atmospheric_lifestyle_without_roots
- **Qualifiers:** mechanism=species_absorb_water_and_nutrients_directly_from_air_via_leaf_trichomes; roots_are_reduced_or_absent; no_soil_contact_needed
- **Evidence:** direct-experimental
- **Source:** Tillandsia physiology literature
- **Confidence:** high

### R-till-04
- **Subject:** taxon:Tillandsia
- **Relationship:** HAS_TRAIT
- **Object:** trait:specialized_leaf_trichomes_for_water_and_nutrient_capture
- **Qualifiers:** structure=leaf_trichomes_are_scale-like_cells_that_absorb_water_and_capture_dust_and_pollen; density_and_coverage_vary_by_species_and_habitat; key_adaptation_for_epiphytism
- **Evidence:** direct-experimental
- **Source:** Tillandsia morphology literature
- **Confidence:** high

### R-till-05
- **Subject:** taxon:Tillandsia usneoides (Spanish moss)
- **Relationship:** HAS_TRAIT
- **Object:** trait:pendulous_growth_form_and_clonal_colonies
- **Qualifiers:** mechanism=long_strand-like_stems_hang_from_host_branches; forms_large_clonal_colonies; iconic_of_southeastern_US_live_oaks
- **Evidence:** observational
- **Source:** Spanish moss biology literature
- **Confidence:** high

### R-till-06
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:CAM_photosynthesis_in_many_species
- **Qualifiers:** mechanism=CAM_photosynthesis_reduces_water_loss_in_epiphytic_lifestyle; common_in_xeric_epiphytes; some_species_are_C3
- **Evidence:** direct-experimental
- **Source:** bromeliad physiology literature
- **Confidence:** high

## Nutrient acquisition

### R-till-07
- **Subject:** taxon:Tillandsia (atmospheric species)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:atmospheric_nutrient_capture
- **Qualifiers:** mechanism=trichomes_absorb_water_vapor,_rainwater,_and_dissolved_nutrients_from_air; capture_dust_and_pollen_provides_minerals; carnivory_is_not_typical_but_some_species_capture_insects
- **Evidence:** direct-experimental
- **Source:** Tillandsia nutrition literature
- **Confidence:** high

### R-till-08
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:phyllosphere_microbes_and_lightly_my corrhizal_associations
- **Qualifiers:** note=epiphytic_lifestyle_limits_my corrhizal_associations; some_species_have_endophytic_fungi_or_bacteria_in_leaves; phyllosphere_communities_contribute_to_nutrition
- **Evidence:** observational
- **Source:** epiphyte microbiome literature
- **Confidence:** medium
- **Notes:** Tillandsia mycorrhizal associations are variable — some species have them, others do not.

## Pollination and reproduction

### R-till-09
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats_moths_and_insects
- **Qualifiers:** mechanism=tubular_flowers_adapted_for_diverse_pollinators; some_species_are_bat-pollinated,_others_moth_or_insect; floral_morphology_varies_by_species
- **Evidence:** observational
- **Source:** Tillandsia pollination literature
- **Confidence:** high

### R-till-10
- **Subject:** taxon:Tillandsia usneoides
- **Relationship:** POLLINATED_BY
- **Object:** fauna:moths_and_other_insects
- **Qualifiers:** mechanism=tiny_flowers_produce_seeds_with_hairs_for_wind_dispersal; primarily_vegetatively_propagated_in_cultivation
- **Evidence:** observational
- **Source:** Spanish moss biology literature
- **Confidence:** medium

## Distribution and ecology

### R-till-11
- **Subject:** taxon:Tillandsia
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Americas_from_southeastern_US_to_South_America
- **Qualifiers:** range=New_South_Wales..._actually_from_southeastern_United_States_to_southern_South_America; highest_diversity_in_tropical_and_subtropical_regions
- **Evidence:** observational
- **Source:** Tillandsia distribution literature
- **Confidence:** high

### R-till-12
- **Subject:** taxon:Tillandsia usneoides
- **Relationship:** GROWS_IN
- **Object:** habitat:southeastern_US_live_oaks_and_other_host_trees
- **Qualifiers:** range=southeastern_United_States; habitat=epiphytic_on_live_oaks_and_other_trees; forms_iconic_drapes_of_gray-green_filaments
- **Evidence:** observational
- **Source:** Spanish moss ecology literature
- **Confidence:** high

### R-till-13
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:epiphytic_on_trees_and_rocks_in_diverse_habitats
- **Qualifiers:** range=from_deserts_to_cloud_forests; some_species_are_rock-dwelling_lithophytes; light_and_water_availability_drive_distribution
- **Evidence:** observational
- **Source:** Tillandsia ecology literature
- **Confidence:** high

## Uses and horticulture

### R-till-14
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** USED_FOR
- **Object:** use:ornamental_(houseplants_and_terrariums)
- **Qualifiers:** evidence_level=established_agronomic; note=major_ornamental_crop_in_horticulture; thousands_of_cultivars; air_plants_popular_in_modern_houseplant_trend
- **Evidence:** observational
- **Source:** horticultural literature
- **Confidence:** high

### R-till-15
- **Subject:** taxon:Tillandsia usneoides
- **Relationship:** USED_FOR
- **Object:** use:traditional_material_(nesting_material,_stuffing)
- **Qualifiers:** evidence_level=traditional_use; note=historically_used_for_bedding_and_nesting_material; Spanish_moss_collections_were_once_a_major_industry
- **Evidence:** historical + ethnobotanical
- **Source:** Spanish moss history literature
- **Confidence:** medium

## Threats and conservation

### R-till-16
- **Subject:** taxon:Tillandsia usneoides
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_pesticide_use
- **Qualifiers:** drivers=deforestation,_pesticide_damage_to_live_oaks,_climate_change; note=Spanish_moss_is_sensitive_to_host_tree_health
- **Evidence:** observational
- **Source:** Spanish moss conservation literature
- **Confidence:** medium

### R-till-17
- **Subject:** taxon:Tillandsia spp.
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_overcollection
- **Qualifiers:** drivers=deforestation,_climate_change,_illegal_collection_for_horticulture; some_species_are_endangered
- **Evidence:** observational
- **Source:** Tillandsia conservation literature
- **Confidence:** high

## Linked corpus documents

- `bromeliad_tank_nutrient.md` — bromeliad nutrient capture
- `epiphytic_cacti.md` — epiphytic cacti
- `orchid_mycorrhiza.md` — epiphyte mycorrhizae
- `11_plant_adaptations/` — epiphytic adaptations
- `17_conservation/` — epiphyte conservation
- `18_plant_geography/` — American distribution
