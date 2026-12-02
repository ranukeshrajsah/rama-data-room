---
title: Relationship Records — Wind Dispersal and the Dandelion Model
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: wind_dispersal_dandelion
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/wind_dispersal_dandelion.md
---

# Wind Dispersal: The Dandelion Pappus Model

This cluster records the relationships of wind dispersal (anemochory) in plants — the mechanisms, structures, and ecological consequences of seeds moving through air. The dandelion (*Taraxacum officinale* agg., Asteraceae) pappus is the iconic example of passive wind dispersal, studied extensively for its aerodynamics and ecological significance.

## Dispersal structures

### R-wind-01
- **Subject:** taxon:wind_dispersed_plants (multiple families)
- **Relationship:** HAS_TRAIT
- **Object:** trait:anemochory
- **Qualifiers:** mechanisms=winged_seeds,_parachutes_(pappus),_plumes,_dust-like_seeds,_balloon-like_structures
- **Evidence:** observational
- **Source:** dispersal biology literature; corpus `06_plant_anatomy_and_morphology/seeds_and_fruits`
- **Confidence:** high

### R-wind-02
- **Subject:** taxon:Taraxacum (dandelion, Asteraceae)
- **Relationship:** HAS_TRAIT
- **Object:** trait:pappus_dispersal_structure
- **Qualifiers:** structure=feathery_parachute_of_bristles_attached_to_seed_(achene); aerodynamics=separated_vortex_ring
- **Evidence:** direct-experimental (fluid dynamics studies)
- **Source:** dandelion aerodynamics literature (e.g., Cummins et al. 2018 *Nature*)
- **Confidence:** high

### R-wind-03
- **Subject:** structure:pappus
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:wind_dispersal_aerodynamics
- **Qualifiers:** mechanism=stable_separated_vortex_ring_above_pappus_reduces_drag_and_allows_long_float_time
- **Evidence:** direct-experimental (wind tunnel + imaging)
- **Source:** pappus aerodynamics literature
- **Confidence:** high

### R-wind-04
- **Subject:** taxon:wind_dispersed_plants
- **Relationship:** DISPERSED_BY
- **Object:** wind
- **Qualifiers:** distance=varies_from_meters_to_kilometers; depends_on_seed_mass,_release_height,_wind_speed
- **Evidence:** observational + modeling
- **Source:** dispersal ecology literature
- **Confidence:** high

## Dispersal strategies

### R-wind-05
- **Subject:** trait:anemochory
- **Relationship:** INTERACTS_WITH
- **Object:** trait:seed_mass_and_terminal_velocity
- **Qualifiers:** tradeoff=light_seeds_with_high_drag_fly_far_but_have_less_reserves; heavy_seeds_fall_nearby_but_have_better_establishment
- **Evidence:** comparative
- **Source:** dispersal ecology literature
- **Confidence:** high

### R-wind-06
- **Subject:** taxon:maple_(Acer)_and_ash_(Fraxinus)_trees
- **Relationship:** HAS_TRAIT
- **Object:** trait:samaras_winged_fruits
- **Qualifiers:** mechanism=winged_fruits_spin_as_they_fall_extending_flight_time
- **Evidence:** direct-experimental (high-speed imaging)
- **Source:** samara aerodynamics literature
- **Confidence:** high

### R-wind-07
- **Subject:** taxon:orchids_and_some_ferns
- **Relationship:** HAS_TRAIT
- **Object:** trait:dust-like_seeds
- **Qualifiers:** seeds=extremely_lightweight_may_resemble_dust; wind_dispersal_over_long_distances
- **Evidence:** observational
- **Source:** orchid biology literature; `orchid_mycorrhiza.md`
- **Confidence:** high

### R-wind-08
- **Subject:** taxon:Cirsium_and_other_thistles
- **Relationship:** HAS_TRAIT
- **Object:** trait:plumed_seeds
- **Qualifiers:** mechanism=feathery_pappus_similar_to_dandelion_but_different_aerodynamic_details
- **Evidence:** observational
- **Source:** dispersal literature
- **Confidence:** high

## Ecological and evolutionary context

### R-wind-09
- **Subject:** process:wind_dispersal
- **Relationship:** REGULATES
- **Object:** process:plant_migration_and_range_expansion
- **Qualifiers:** importance=key_mechanism_for_colonizing_new_habitats,_especially_after_disturbance
- **Evidence:** observational + modeling
- **Source:** dispersal ecology literature
- **Confidence:** high

### R-wind-10
- **Subject:** process:wind_dispersal
- **Relationship:** REGULATES
- **Object:** process:invasive_species_spread
- **Qualifiers:** concern=wind-dispersed_species_can_spread_rapidly_and_unpredictably
- **Evidence:** observational
- **Source:** invasion biology literature; `17_conservation/invasive_species`
- **Confidence:** high

### R-wind-11
- **Subject:** trait:anemochory
- **Relationship:** INTERACTS_WITH
- **Object:** trait:seed_size_tradeoff
- **Qualifiers:** constraint=very_small_seeds_have_limited_resources_for_establishment; "seed rain" vs "seed shadow" patterns
- **Evidence:** comparative
- **Source:** dispersal ecology literature
- **Confidence:** high

### R-wind-12
- **Subject:** taxon:Taraxacum
- **Relationship:** HAS_TRAIT
- **Object:** trait:aggressive_colonizer
- **Qualifiers:** note=dandelions_are_successful_wind-dispersed_colonizers_of_disturbed_habitats_and_lawns
- **Evidence:** observational
- **Source:** weed ecology literature
- **Confidence:** high

## Agricultural and horticultural relevance

### R-wind-13
- **Subject:** taxon:wind_dispersed_crop_weeds
- **Relationship:** INTERACTS_WITH
- **Object:** use:crop_contamination_and_weed_spread
- **Qualifiers:** examples=dandelion,_thistle,_maple_seeds_in_compost_and_grain
- **Evidence:** observational
- **Source:** weed science literature
- **Confidence:** high

### R-wind-14
- **Subject:** trait:anemochory
- **Relationship:** USED_FOR
- **Object:** use:ecological_restoration_(native_wind-dispersed_species)
- **Qualifiers:** application=selecting_native_species_for_restoration_based_on_dispersal_traits
- **Evidence:** observational
- **Source:** restoration ecology literature
- **Confidence:** medium

## Comparative dispersal syndromes

### R-wind-15
- **Subject:** trait:anemochory
- **Relationship:** INTERACTS_WITH
- **Object:** trait:zoochory_and_hydrochory
- **Qualifiers:** comparison=wind_vs_animal_vs_water_dispersal; each_has_different_advantages_and_constraints
- **Evidence:** comparative
- **Source:** dispersal syndrome literature
- **Confidence:** high

## Linked corpus documents

- `06_plant_anatomy_and_morphology/seeds_and_fruits` — dispersal structures
- `10_plant_ecology/` — dispersal ecology, metapopulation dynamics
- `11_plant_adaptations/` — dispersal adaptations
- `17_conservation/invasive_species` — wind-dispersed invasives
