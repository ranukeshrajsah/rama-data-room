---
title: "Relationship Records — Carnivorous Plants: Darlingtonia and Heliamphora"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/carnivorous_darlingtonia_heliamphora.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: carnivorous_darlingtonia_heliamphora
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Carnivorous Plants: Darlingtonia and Heliamphora

This cluster records the relationships of two specialized carnivorous pitcher plants: **California pitcher plant** (*Darlingtonia californica*, family Sarraceniaceae) and **sun pitcher plants** (*Heliamphora* spp., family Sarraceniaceae). Both are North/South American pitcher plants with unique trapping mechanisms and extreme habitat specialization — *Darlingtonia* is a California endemic while *Heliamphora* is restricted to the tepuis (table mountains) of the Guiana Highlands.

## Taxonomic placement

### R-carn-01
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** BELONGS_TO
- **Object:** taxon:Sarraceniaceae
- **Qualifiers:** rank=species; note=monotypic_genus; endemic_to_northern_California_and_oregon
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Sarraceniaceae in Ericales)
- **Confidence:** high

### R-carn-02
- **Subject:** taxon:Heliamphora (sun pitcher plants)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Sarraceniaceae
- **Qualifiers:** rank=genus; note=~23_species_estimates_vary; endemic_to_Guiana_Highlands_(tepuis)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Sarraceniaceae taxonomy
- **Confidence:** high

### R-carn-03
- **Subject:** taxon:Sarraceniaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Ericales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Darlingtonia californica — trapping mechanism

### R-carn-04
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** HAS_TRAIT
- **Object:** trait:pitfall_trap_with_translucent_false_windows
- **Qualifiers:** structure=tubular_leaves_with_translucent_spots_that_confuse_insects_into_flying_upward_into_trap; unique_among_carnivorous_plants
- **Evidence:** direct-experimental (behavioral studies)
- **Source:** Darlingtonia trapping literature (Siefert et al.; Federle)
- **Confidence:** high

### R-carn-05
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:passive_pitfall_trapping_with_digestive_fluid
- **Qualifiers:** mechanism=prey_enter_via_flared_opening,_slide_down_into_water-filled_urn,_drown_and_dissolve; fluid_contains_enzymes_and_bacteria_for_digestion
- **Evidence:** direct-experimental
- **Source:** Darlingtonia physiology literature
- **Confidence:** high

### R-carn-06
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** GROWS_IN
- **Object:** habitat:California_and_Oregon_cold_mineral_seep_bogs
- **Qualifiers:** habitat=sphagnum_bogs_with_cold_spring_water; soils=nutrient-poor_peat; endemic_to_northern_California_and_southwestern_Oregon
- **Evidence:** observational
- **Source:** Darlingtonia ecology literature
- **Confidence:** high

### R-carn-07
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** HAS_TRAIT
- **Object:** trait:cold-tolerance_and_frost_hardy
- **Qualifiers:** note=tolerates_freezing_temperatures; one_of_few_carnivorous_plants_with_significant_frost_tolerance
- **Evidence:** direct-experimental
- **Source:** carnivorous plant physiology literature
- **Confidence:** high

## Heliamphora — trapping mechanism

### R-carn-08
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:pitfall_trap_with_waxed_zone_and_hoods
- **Qualifiers:** structure=leaves_form_jug-shaped_traps_with_overhanging_hoods; waxy_zone_causes_insects_to_slip_into_fluid; some_species_have_bristles_or_hoods_to_prevent_escape
- **Evidence:** direct-experimental
- **Source:** Heliamphora morphology literature
- **Confidence:** high

### R-carn-09
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:passive_pitfall_trapping_with_digestion
- **Qualifiers:** mechanism=insects_fall_into_fluid,_drown,_and_are_digested_by_enzymes_and_bacteria; some_species_have_bristle-lined_horns_to_channel_prey
- **Evidence:** direct-experimental
- **Source:** Heliamphora physiology literature
- **Confidence:** high

### R-carn-10
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:Guiana_Highlands_tepuis (table mountains)
- **Qualifiers:** range=endemic_to_Guiana_Shield_tepuis_(Venezuela,_Brazil,_Guyana); habitat=high-altitude_boggy_plateaus_with_constant_moisture
- **Evidence:** observational
- **Source:** tepui ecology literature
- **Confidence:** high

### R-carn-11
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:extreme_endemism_and_island_biogeography
- **Qualifiers:** note=each_tepui_has_its_own_Heliamphora_species; classic_island_biogeography_example; many_species_have_tiny_ranges
- **Evidence:** observational
- **Source:** tepui biogeography literature
- **Confidence:** high

## Shared carnivorous traits

### R-carn-12
- **Subject:** taxon:Sarraceniaceae (Darlingtonia and Heliamphora)
- **Relationship:** HAS_TRAIT
- **Object:** trait:carnivory_and_nutrient_capture_from_prey
- **Qualifiers:** function=obtain_N_and_P_from_insect_prey_in_nutrient-poor_habitats; mechanism=drowning_and_digestion
- **Evidence:** direct-experimental
- **Source:** carnivorous plant literature
- **Confidence:** high

### R-carn-13
- **Subject:** taxon:Sarraceniaceae
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:bacterial_and_enzymatic_digestion_communities
- **Qualifiers:** note=digestive_fluid_contains_bacteria_and_enzymes; plants_secrete_enzymes_but_bacteria_contribute_to_digestion; complex_microbiome
- **Evidence:** direct-experimental (metagenomic studies)
- **Source:** pitcher plant microbiome literature
- **Confidence:** high

### R-carn-14
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees_(especially_andrenid_bees)
- **Qualifiers:** mechanism=flowers_are_large_and_showy; bees_enter_petal_chamber_and_exit_carrying_pollen; specialized_but_not_obligate_mutualism
- **Evidence:** direct-experimental
- **Source:** Darlingtonia pollination literature
- **Confidence:** medium

### R-carn-15
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats_(likely)_and_other_insects
- **Qualifiers:** note=pollination_biology_less_well_studied; tepui_environment_suggests_bat_or_insect_pollination
- **Evidence:** observational
- **Source:** Heliamphora ecology literature
- **Confidence:** low
- **Notes:** Pollination biology of Heliamphora is poorly documented — a research gap.

## Conservation and threats

### R-carn-16
- **Subject:** taxon:Darlingtonia californica
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_collection
- **Qualifiers:** drivers=peat_mining,_drainage,_horticultural_collection,_climate_change; conservation_status=protected_in_California
- **Evidence:** observational
- **Source:** California conservation literature
- **Confidence:** high

### R-carn-17
- **Subject:** taxon:Heliamphora spp.
- **Relationship:** THREATENED_BY
- **Object:** process:mining_and_habitat_degradation_on_tepuis
- **Qualifiers:** drivers=bauxite_mining,_tourism,_climate_change; note=tepui_endemics_extremely_vulnerable_to_any_disturbance
- **Evidence:** observational
- **Source:** tepui conservation literature
- **Confidence:** high

## Linked corpus documents

- `sarracenia_fluid_digest.md` — Sarracenia pitcher plants
- `nepenthes_digestion.md` — tropical pitcher plants
- `sundew_nutrient_capture.md` — sundew traps
- `11_plant_adaptations/` — carnivory as nutrient adaptation
- `17_conservation/` — carnivorous plant conservation
