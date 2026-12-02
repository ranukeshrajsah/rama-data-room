---
title: Relationship Records — Frugivory and Seed Dispersal
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: frugivory_seed_dispersal
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/frugivory_seed_dispersal.md
---

# Frugivory and Seed Dispersal — Animal-Mediated Fruit Ecology

This cluster records the relationships of **frugivory** — animals eating fleshy fruits and dispersing seeds — one of the most widespread plant–animal mutualisms. Covers bird, mammal, and bat dispersal; fleshy fruit syndromes; seed fate after ingestion; and the coevolution of fruit traits with disperser behavior. Complements `wind_dispersal_dandelion.md` (abiotic dispersal) and `figs_keystone_resource.md` (figs as frugivore resource).

## The frugivory mutualism

### R-frug-01
- **Subject:** process:frugivory
- **Relationship:** PART_OF_PROCESS
- **Object:** process:seed_dispersal
- **Qualifiers:** mechanism=animals_eat_fleshy_fruits_and_excrete_or_cache_seeds_away_from_parent_plant; plant_gets_dispersal,_animal_gets_nutrition
- **Evidence:** comparative
- **Source:** frugivory literature (Howe; Levey; Janzen)
- **Confidence:** high

### R-frug-02
- **Subject:** trait:fleshy_fruits
- **Relationship:** HAS_TRAIT
- **Object:** trait:coevolution_with_dispersers
- **Qualifiers:** note=fleshy_fruit_size,_color,_sugar_content,_and_seed_size_co-vary_with_disperser_body_size_and_behavior; see `coevolution_pollinator_syndrome.md` for_parallel_in_pollination
- **Evidence:** comparative
- **Source:** frugivory coevolution literature
- **Confidence:** high

### R-frug-03
- **Subject:** trait:fleshy_fruits
- **Relationship:** HAS_TRAIT
- **Object:** trait:fruit_color_signaling
- **Qualifiers:** note=fruits_evolve_colors_conspicuous_to_target_dispersers_(red_for_birds,_dark_for_mammals,_pale_for_bats); unripe_fruits_stay_green/cryptic
- **Evidence:** comparative
- **Source:** fruit color literature
- **Confidence:** high

## Major disperser groups

### R-frug-04
- **Subject:** process:frugivory
- **Relationship:** DISPERSED_BY
- **Object:** fauna:birds (frugivorous birds)
- **Qualifiers:** note=birds_are_major_fleshy-fruit_dispersers_in_tropical_and_temperate_forests; see `hummingbird_ornithophily.md` for_pollination_comparison
- **Evidence:** observational
- **Source:** ornithochory literature
- **Confidence:** high

### R-frug-05
- **Subject:** process:frugivory
- **Relationship:** DISPERSED_BY
- **Object:** fauna:mammals (primates, rodents, ungulates, bats)
- **Qualifiers:** note=mammals_dispersed_fleshy_fruits_throughout_evolutionary_history; bats_are_important_night_dispersers_in_tropics
- **Evidence:** observational
- **Source:** mammal frugivory literature
- **Confidence:** high

### R-frug-06
- **Subject:** process:frugivory
- **Relationship:** HAS_TRAIT
- **Object:** trait:legume_and_dry_fruit_dispersal
- **Qualifiers:** note=not_all_seeds_are_dispersed_by_fruits; legumes_use_explosive_dehiscence,_wind,_or_animals; see `wind_dispersal_dandelion.md`
- **Evidence:** comparative
- **Source:** seed dispersal literature
- **Confidence:** high

## Seed fate and germination

### R-frug-07
- **Subject:** process:frugivory
- **Relationship:** HAS_TRAIT
- **Object:** trait:gut_passage_and_seed_viability
- **Qualifiers:** note=passage_through_animal_gut_can_enhance_or_reduce_germination; scarification_and_manure_effects_are_common
- **Evidence:** comparative
- **Source:** seed dispersal effectiveness literature
- **Confidence:** high

### R-frug-08
- **Subject:** process:frugivory
- **Relationship:** HAS_TRAIT
- **Object:** trait:seed_dispersal_effectiveness
- **Qualifiers:** note=not_all_visits_result_in_successful_dispersal; dispersal_quality_depends_on_handler_behavior,_seed_treatment,_and_destination_quality
- **Evidence:** comparative
- **Source:** dispersal effectiveness literature (Schupp)
- **Confidence:** high

## Community and conservation ecology

### R-frug-09
- **Subject:** process:frugivory
- **Relationship:** HAS_TRAIT
- **Object:** trait:keystone_frugivores
- **Qualifiers:** note=some_animals_dispersed_disproportionate_numbers_of_plant_species; loss_of_key_frugivores_can_disrupt_plant_recruitment
- **Evidence:** observational
- **Source:** frugivore conservation literature
- **Confidence:** high

### R-frug-10
- **Subject:** process:frugivory
- **Relationship:** THREATENED_BY
- **Object:** process:frugivore_decline
- **Qualifiers:** threats=habitat_loss,_hunting,_invasive_predators; note=frugivore_declines_can_cascade_to_plant_recruitment_failure
- **Evidence:** observational
- **Source:** defaunation literature
- **Confidence:** high

## Linked corpus documents

- `wind_dispersal_dandelion.md` — wind dispersal
- `figs_keystone_resource.md` — figs as frugivore resource
- `coevolution_pollinator_syndrome.md` — coevolution
- `10_plant_ecology/` — plant-animal interactions
- `17_conservation/` — defaunation
