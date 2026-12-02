---
title: Relationship Records — Pollinator Syndromes and Coevolution
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: coevolution_pollinator_syndrome
biological_scale: organismal
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/coevolution_pollinator_syndrome.md
---

# Pollinator Syndromes and Floral Coevolution

This cluster records the relationships between floral traits and pollinator types — the concept of pollination syndromes where flower morphology, color, scent, and reward match specific pollinator functional groups. This is a comparative framework synthesized across many plant–pollinator pairs documented elsewhere in the corpus.

## Syndrome framework

### R-coev-01
- **Subject:** trait:pollination_syndrome
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:pollinator_functional_groups (bees, moths, butterflies, birds, bats, flies)
- **Qualifiers:** definition=correlated_flower_traits_adapted_to_specific_pollinator_types
- **Evidence:** comparative
- **Source:** pollination biology literature (Faegri & van der Pijl; Proctor et al.)
- **Confidence:** high
- **Notes:** Syndromes are statistical tendencies, not strict laws — many flowers are generalist or show mixed traits.

### R-coev-02
- **Subject:** process:pollination
- **Relationship:** REGULATES
- **Object:** trait:floral_trait_evolution
- **Qualifiers:** mechanism=pollinator-mediated_selection_favors_matching_traits_over_time
- **Evidence:** comparative + experimental
- **Source:** pollination evolution literature
- **Confidence:** high

## Major syndromes

### R-coev-03
- **Subject:** trait:bee_pollinated_flowers
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees (Hymenoptera)
- **Qualifiers:** traits=often_blue_or_purple,_sweet_scent,_landing_platform,_moderate_nectar; examples=lavender,_clover,_many_fruits
- **Evidence:** observational + experimental
- **Source:** pollination syndrome literature
- **Confidence:** high

### R-coev-04
- **Subject:** trait:bird_pollinated_flowers (ornithophily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hummingbirds_and_sunbirds
- **Qualifiers:** traits=red_or_orange,_tubular,_no_scent,_copious_dilute_nectar,_robust_structure; examples=fuchsias,_some_eucalypts,_bromeliads
- **Evidence:** observational + experimental
- **Source:** ornithophily literature
- **Confidence:** high

### R-coev-05
- **Subject:** trait:moth_pollinated_flowers (phalaenophily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:moths (especially_hovering_sphingids)
- **Qualifiers:** traits=white_or_pale,_strong_fragrance_at_night,_long_spurs,_abundant_nectar; examples=night-blooming_jasmine,_tobacco,_some_orchids
- **Evidence:** observational
- **Source:** sphingophily literature
- **Confidence:** high

### R-coev-06
- **Subject:** trait:bat_pollinated_flowers (chiropterophily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats (megabats_and_some_microbats)
- **Qualifiers:** traits=large_dull_flowers,_night_blooming,_strong_musky_scent,_copious_nectar,_often_cauliflorous; examples=banyan,_cacao,_some_palm_species
- **Evidence:** observational
- **Source:** bat pollination literature
- **Confidence:** high

### R-coev-07
- **Subject:** trait:butterfly_pollinated_flowers (psychophily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:butterflies
- **Qualifiers:** traits=bright_colors,_flat_landing_platform,_moderate_nectar,_day_blooming
- **Evidence:** observational
- **Source:** psychophily literature
- **Confidence:** high

### R-coev-08
- **Subject:** trait:fly_pollinated_flowers (myophily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:flies (including_deceptive_fly_pollination)
- **Qualifiers:** traits=often_dull_or_trap-like,_sometimes_fungal_mimicry_or_carrion_scent; examples=Arisaema,_Amorphophallus,_some_orchids
- **Evidence:** observational + experimental
- **Source:** myophily literature; `cobra_lily_pollination.md`
- **Confidence:** high

### R-coev-09
- **Subject:** trait:wind_pollination (anemophily)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:pollen_transfer
- **Qualifiers:** traits=inconspicuous_flowers,_no_showy_corolla,_produce_large_amounts_of_lightweight_pollen,_stigmas_feathery; examples=grasses,_oaks,_many_trees
- **Evidence:** observational
- **Source:** anemophily literature
- **Confidence:** high

### R-coev-10
- **Subject:** trait:self_pollination_and_apomixis
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:reproduction_without_pollen_transfer
- **Qualifiers:** context=reproductive_assurance_when_pollinators_scarce; common_in_island_or_high_l_atitude_species
- **Evidence:** observational + experimental
- **Source:** mating system literature
- **Confidence:** high

## Coevolutionary patterns

### R-coev-11
- **Subject:** process:coevolution
- **Relationship:** REGULATES
- **Object:** trait:floral_pollinator_match
- **Qualifiers:** mechanism=reciprocal_selection_favors_matching; can_produce_species-specific_interactions
- **Evidence:** comparative + experimental
- **Source:** coevolution literature; corpus `04_plant_evolution`
- **Confidence:** high

### R-coev-12
- **Subject:** taxon:highly_specialized_pairs (e.g., fig-fig_wasp,_yucca-yucca_moth,_some_orchids)
- **Relationship:** HAS_TRAIT
- **Object:** trait:obligate_mutualism_or_extreme_specialization
- **Qualifiers:** examples=see `fig_wasp_pollination.md`,`yucca_moth_pollination.md`; often_one_to_one
- **Evidence:** direct-experimental
- **Source:** specialized mutualism literature
- **Confidence:** high

### R-coev-13
- **Subject:** trait:generalist_pollination
- **Relationship:** INTERACTS_WITH
- **Object:** trait:pollinator_scarcity_insurance
- **Qualifiers:** strategy=broad_flower_traits_attract_many_pollinator_types; advantage_in_unpredictable_environments
- **Evidence:** observational + experimental
- **Source:** pollination ecology literature
- **Confidence:** high

### R-coev-14
- **Subject:** process:pollinator_decline
- **Relationship:** THREATENS
- **Object:** trait:pollination_services
- **Qualifiers:** drivers=habitat_loss,_pesticides,_climate_change,_disease; consequence=reduced_fruit_set_and_crop_yield
- **Evidence:** observational + experimental
- **Source:** pollinator decline literature; `17_conservation`
- **Confidence:** high

## Applications

### R-coev-15
- **Subject:** trait:pollination_syndromes
- **Relationship:** USED_FOR
- **Object:** use:crop_pollination_management
- **Qualifiers:** applications=orchard_design,_greenhouse_pollination,_pollinator_habitat_restoration
- **Evidence:** observational + experimental
- **Source:** agricultural pollination literature; `14_agricultural_botany`
- **Confidence:** high

### R-coev-16
- **Subject:** trait:floral_color_and_scent
- **Relationship:** USED_FOR
- **Object:** use:floriculture_and_ornamental_breeding
- **Qualifiers:** breeding_for_pollinator_attractiveness_and_aesthetic_traits
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

## Linked corpus documents

- `10_plant_ecology/` — pollination ecology
- `04_plant_evolution/` — coevolution
- `09_plant_development_and_reproduction/` — flower development
- `fig_wasp_pollination.md`, `yucca_moth_pollination.md`, `cobra_lily_pollination.md` (this folder)
- `17_conservation/` — pollinator decline
