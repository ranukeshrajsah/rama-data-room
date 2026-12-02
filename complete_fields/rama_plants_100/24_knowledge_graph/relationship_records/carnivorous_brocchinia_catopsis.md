---
title: "Relationship Records — Carnivorous Plants: Brocchinia and Catopsis"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/carnivorous_brocchinia_catopsis.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: carnivorous_brocchinia_catopsis
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Carnivorous Plants: Brocchinia and Catopsis

This cluster records the relationships of two bromeliad genera with carnivorous or carnivory-like adaptations: **Brocchinia** (*Brocchinia* spp., family Bromeliaceae) — Guyanese tepui endemic pitcher bromeliads that are true carnivores — and **Catopsis** (*Catopsis* spp., Bromeliaceae) — bromeliads with pitfall-like tank traps that are facultative carnivores. These are unusual because they are monocots (commelinids) that evolved carnivory independently from the eudicot carnivorous plants.

## Taxonomic placement

### R-carn5-01
- **Subject:** taxon:Brocchinia (B. reducta and relatives)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Bromeliaceae
- **Qualifiers:** rank=genus; note=~20_species_estimates_vary; endemic_to_Guiana_Highlands_(tepuis); some_species_are_pitfall_traps
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Bromeliaceae taxonomy
- **Confidence:** high

### R-carn5-02
- **Subject:** taxon:Catopsis (C. berteroniana, C. nutans, etc.)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Bromeliaceae
- **Qualifiers:** rank=genus; note=~20_species_estimates_vary; Neotropical_epiphytes_and_terrestrials; some_have_pitfall-like_tanks
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Catopsis taxonomy
- **Confidence:** high

### R-carn5-03
- **Subject:** taxon:Bromeliaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016 (Bromeliaceae in Poales)
- **Confidence:** high

## Brocchinia — carnivorous bromeliad

### R-carn5-04
- **Subject:** taxon:Brocchinia reducta
- **Relationship:** HAS_TRAIT
- **Object:** trait:pitcher-shaped_leaf_tanks_with_carnivorous_function
- **Qualifiers:** structure=leaves_form_erect_pitfall_traps_with_fluid; similar_to_Sarracenia_but_in_bromeliad_family; waxy_zone_and_hairs_channel_prey
- **Evidence:** direct-experimental
- **Source:** Brocchinia morphology literature (Givnish et al.)
- **Confidence:** high

### R-carn5-05
- **Subject:** taxon:Brocchinia reducta
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:pitfall_trapping_and_digestion_of_insects
- **Qualifiers:** mechanism=insects_enter_trap,_slide_into_fluid,_drown,_and_are_digested_by_enzymes_and_bacteria; plant_absorbs_released_nutrients; confirmed_as_true_carnivore
- **Evidence:** direct-experimental
- **Source:** Brocchinia physiology literature
- **Confidence:** high
- **Notes:** Brocchinia is one of the few confirmed carnivorous monocots — carnivory evolved independently from eudicot carnivorous plants.

### R-carn5-06
- **Subject:** taxon:Brocchinia spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:Guiana_Highlands_tepuis
- **Qualifiers:** range=endemic_to_Guiana_Shield_tepuis_(Venezuela,_Brazil,_Guyana); habitat=high-altitude_boggy_plateaus_and_rocky_outcrops
- **Evidence:** observational
- **Source:** tepui ecology literature
- **Confidence:** high

### R-carn5-07
- **Subject:** taxon:Brocchinia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:phytotelmata_and_detrital_nutrient_capture
- **Qualifiers:** note=some_Brocchinia_species_are_not_carnivorous_but_use_phytotelmata_(water-filled_leaf_tanks)_to_capture_detritus_and_organic_matter; continuum_from_detritivory_to_carnivory
- **Evidence:** direct-experimental
- **Source:** bromeliad nutrition literature
- **Confidence:** high

## Catopsis — facultative carnivorous bromeliads

### R-carn5-08
- **Subject:** taxon:Catopsis berteroniana and C. nutans
- **Relationship:** HAS_TRAIT
- **Object:** trait:pitcher-like_tank_with_slippery_walls
- **Qualifiers:** structure=leaves_form_tall_tanks_with_overhanging_lips_and_slippery_walls; insects_enter_and_cannot_escape; prey_falls_into_fluid
- **Evidence:** direct-experimental
- **Source:** Catopsis morphology literature (Adlassnig et al.)
- **Confidence:** high

### R-carn5-09
- **Subject:** taxon:Catopsis spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:facultative_carnivory_and_detritivory
- **Qualifiers:** mechanism=tank_fluid_contains_enzymes_and_bacteria_that_digest_trapped_insects; however_detritus_and_organic_matter_may_be_primary_nutrient_source; carnivory_is_facultative_not_obligate
- **Evidence:** direct-experimental
- **Source:** Catopsis nutrition literature
- **Confidence:** high
- **Notes:** Catopsis is often classified as a "carnivorous bromeliad" but the evidence suggests facultative carnivory — detritus may contribute more nutrients than prey.

### R-carn5-10
- **Subject:** taxon:Catopsis spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:Neotropical_tropical_forests_epiphytic_and_terrestrial
- **Qualifiers:** range=Neotropics_(Mexico_to_South_America,_Caribbean); habitat=epiphytes_on_tree_branches_or_terrestrials_on_forest_floor
- **Evidence:** observational
- **Source:** Catopsis ecology literature
- **Confidence:** high

### R-carn5-11
- **Subject:** taxon:Catopsis spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats_and_moths
- **Qualifiers:** mechanism=tubular_flowers_adapted_for_bat_or_moth_pollination; night-blooming_in_some_species
- **Evidence:** observational
- **Source:** bromeliad pollination literature
- **Confidence:** medium

## Bromeliad carnivory spectrum

### R-carn5-12
- **Subject:** taxon:Bromeliaceae (carnivorous_or_detritivorous species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:continuum_from_detritivory_to_carnivory
- **Qualifiers:** spectrum=phytotelmata_detritivory_(most_bromeliads)→facultative_carnivory_(Catopsis)→obligate_carnivory_(Brocchinia_reducta); carnivory_evolved_once_in_Bromeliaceae
- **Evidence:** comparative
- **Source:** bromeliad carnivory literature (Givnish et al.)
- **Confidence:** high
- **Notes:** `bromeliad_tank_nutrient.md` covers the detritivory end of this spectrum.

### R-carn5-13
- **Subject:** taxon:Brocchinia and Catopsis
- **Relationship:** HAS_TRAIT
- **Object:** trait:monocot_carnivory_independent_origin
- **Qualifiers:** note=carnivory_in_Bromeliaceae_(commelinids)_is_independent_of_carnivory_in_eudicots; convergent_evolution_across_angiosperms
- **Evidence:** comparative phylogenetic
- **Source:** carnivorous plant evolution literature
- **Confidence:** high

### R-carn5-14
- **Subject:** taxon:Brocchinia and Catopsis
- **Relationship:** HAS_TRAIT
- **Object:** trait:CAM_or_C3_photosynthesis_with_pitfall_adaptations
- **Qualifiers:** note=bromeliads_use_various_photosynthetic_pathways; carnivorous_species_in_tepuis_may_use_C3_or_CAM; adaptation_to_nutrient-poor_habitats
- **Evidence:** direct-experimental
- **Source:** bromeliad physiology literature
- **Confidence:** medium

## Nutrient acquisition and ecology

### R-carn5-15
- **Subject:** taxon:Brocchinia reducta
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:significant_nutrient_uptake_from_prey
- **Qualifiers:** note=isotope_studies_show_that_Brocchinia_gets_substantial_N_and_P_from_insect_prey; carnivory_is_not_just_incidental_but_functionally_important
- **Evidence:** direct-experimental (stable_isotope_analysis)
- **Source:** Brocchinia nutrition literature
- **Confidence:** high

### R-carn5-16
- **Subject:** taxon:Catopsis spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:mixed_nutrient_acquisition_(detritus_and_prey)
- **Qualifiers:** note=detritus_may_contribute_more_than_prey_to_nutrition; carnivory_is_supplementary_not_obligate; facultative_strategy
- **Evidence:** direct-experimental
- **Source:** Catopsis nutrition literature
- **Confidence:** high

## Conservation

### R-carn5-17
- **Subject:** taxon:Brocchinia spp.
- **Relationship:** THREATENED_BY
- **Object:** process:mining_and_habitat_degradation_on_tepuis
- **Qualifiers:** drivers=bauxite_mining,_tourism,_climate_change; note=tepui_endemics_extremely_vulnerable
- **Evidence:** observational
- **Source:** tepui conservation literature
- **Confidence:** high

### R-carn5-18
- **Subject:** taxon:Catopsis spp.
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation_and_habitat_loss
- **Qualifiers:** drivers=tropical_deforestation,_land_use_change; note=some_species_have_limited_ranges
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

## Linked corpus documents

- `bromeliad_tank_nutrient.md` — bromeliad phytotelmata
- `sundew_nutrient_capture.md` — other carnivorous plants
- `carnivorous_darlingtonia_heliamphora.md` — pitcher plants
- `11_plant_adaptations/` — carnivory in monocots
- `17_conservation/` — tepui conservation
