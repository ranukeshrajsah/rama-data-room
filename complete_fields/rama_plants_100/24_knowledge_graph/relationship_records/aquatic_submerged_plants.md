---
title: "Relationship Records — Aquatic Plants: Submerged Species"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/aquatic_submerged_plants.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: aquatic_submerged_plants
evidence_type: observational
confidence: high
sources: see References section
---

# Aquatic Plants: Submerged Species

This cluster records relationships of submerged aquatic plants (hydrophytes that grow entirely underwater) beyond floating-leaved species: **pondweeds** (*Potamogeton*), **waterweeds** (*Elodea*, *Egeria*, *Hydrilla*), **fanwort** (*Cabomba*), **coontail** (*Ceratophyllum*), **duckweeds** (*Lemna*, *Spirodela*, *Wolffia* — though technically floating), **watermilfoils** (*Myriophyllum*), and **hornworts** (*Ceratophyllum*). These plants are critical components of freshwater ecosystems and some are major invasive species.

## Taxonomic placement

### R-subaq-01
- **Subject:** taxon:Potamogeton (pondweeds)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Potamogetonaceae
- **Qualifiers:** rank=genus; note=~90-150_species_estimates_vary; submerged_and_floating-leaved_aquatics; global_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Potamogetonaceae taxonomy
- **Confidence:** high

### R-subaq-02
- **Subject:** taxon:Hydrilla verticillata
- **Relationship:** BELONGS_TO
- **Object:** taxon:Hydrocharitaceae
- **Qualifiers:** rank=species; note=major_invasive_submerged_aquatic_plant; native_to_tropical_Asia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-subaq-03
- **Subject:** taxon:Elodea, Egeria, and Hydrilla
- **Relationship:** BELONGS_TO
- **Object:** taxon:Hydrocharitaceae
- **Qualifiers:** note=these_genera_are_major_submerged_aquatic_plants; some_are_invasive
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-subaq-04
- **Subject:** taxon:Ceratophyllum (hornworts/coontail)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Ceratozeratophyllaceae
- **Qualifiers:** rank=genus; note=~30_species_estimates_vary; rootless_submerged_aquatics; global_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-subaq-05
- **Subject:** taxon:Lemna, Spirodela, Wolffia (duckweeds)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Araceae
- **Qualifiers:** note=tiny_free-floating_aquatics; Wolffia_has_smallest_known_flowering_plant_genome; major_components_of_freshwater_ecosystems
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

## Submerged adaptations

### R-subaq-06
- **Subject:** taxon:submerged_aquatic_plants_(Potamogeton,_Elodea,_Ceratophyllum,_etc.)
- **Relationship:** HAS_TRAIT
- **Object:** trait:fully_submerged_lifestyle
- **Qualifiers:** mechanism=plants_grow_entirely_underwater; leaves_are_finely_dissected_or_flat_to_maximize_surface_area; gas_exchange_occurs_directly_from_water
- **Evidence:** direct-experimental
- **Source:** submerged aquatic plant literature
- **Confidence:** high

### R-subaq-07
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:no_cuticle_and_thin_leaves_for_gas_exchange
- **Qualifiers:** mechanism=submerged_leaves_have_no_cuticle; thin_leaf_tissues_allow_direct_gas_diffusion_from_water; stomata_are_reduced_or_absent
- **Evidence:** direct-experimental
- **Source:** aquatic plant anatomy literature
- **Confidence:** high

### R-subaq-08
- **Subject:** taxon:Ceratophyllum
- **Relationship:** HAS_TRAIT
- **Object:** trait:rootless_lifestyle
- **Qualifiers:** mechanism=plants_have_no_roots; absorb_water_and_nutrients_directly_from_water_through_leaves_and_stems; anchored_by_modified_leaves_or_float freely
- **Evidence:** direct-experimental
- **Source:** Ceratophyllum biology literature
- **Confidence:** high

### R-subaq-09
- **Subject:** taxon:duckweeds_(Lemna,_Spirodela,_Wolffia)
- **Relationship:** HAS_TRAIT
- **Object:** trait:tiny_size_and_rapid_clonal_reproduction
- **Qualifiers:** mechanism=tiny_free-floating_thalli_(reduced_stems_and_leaves); reproduce_rapidly_by_budding; can_double_population_in_days; form_dense_mat_covering_water_surface
- **Evidence:** direct-experimental
- **Source:** duckweed biology literature
- **Confidence:** high

## Reproduction and dispersal

### R-subaq-10
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:hydrophilous_pollen_and_underwater_pollination
- **Qualifiers:** mechanism=some_species_have_filamentous_pollen_that_floats_on_water; others_have_underwater_pollination; flowers_may_be_submerged_or_emerge
- **Evidence:** direct-experimental
- **Source:** aquatic plant pollination literature
- **Confidence:** high

### R-subaq-11
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** DISPERSED_BY
- **Object:** process:vegetative_fragments_and_water_currents
- **Qualifiers:** mechanism=stem_fragments_break_off_and_drift_to_new_locations; seeds_float_and_are_dispersed_by_water; fragmentation_is_major_colonization_mechanism
- **Evidence:** observational
- **Source:** aquatic plant dispersal literature
- **Confidence:** high

### R-subaq-12
- **Subject:** taxon:duckweeds
- **Relationship:** DISPERSED_BY
- **Object:** fauna:waterfowl_and_water_currents
- **Qualifiers:** mechanism=tiny_plants_adhere_to_waterfowl_feathers_and_feet; also_dispersed_by_water_currents_and_storms; extremely_effective_dispersers
- **Evidence:** observational
- **Source:** duckweed dispersal literature
- **Confidence:** high

## Ecosystem roles

### R-subaq-13
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna:fish_invertebrates_and_microorganisms
- **Qualifiers:** mechanism=plants_provide_cover_and_nursery_habitat_for_fish; surfaces_support_periphyton_and_invertebrates; contribute_to_aquatic_food_webs
- **Evidence:** observational
- **Source:** freshwater ecology literature
- **Confidence:** high

### R-subaq-14
- **Subject:** taxon:duckweeds
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:nutrient_removal_and_water_treatment
- **Qualifiers:** mechanism=duckweeds_absorb_nutrients_(N,_P)_rapidly; used_in_wastewater_treatment_and_phytoremediation; high_protein_content_makes_them_animal_feed
- **Evidence:** direct-experimental
- **Source:** duckweed ecology literature
- **Confidence:** high

### R-subaq-15
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:oxygenation_and_primary_production
- **Qualifiers:** mechanism=submerged_plants_produce_oxygen_during_photosynthesis; contribute_significantly_to_freshwater_primary_production; support_aquatic_food_webs
- **Evidence:** observational
- **Source:** freshwater ecology literature
- **Confidence:** high

## Invasive species

### R-subaq-16
- **Subject:** taxon:Hydrilla verticillata
- **Relationship:** INVASIVE_IN
- **Object:** place:US_southern_states_and_other_regions
- **Qualifiers:** impact=aggressive_invasive_submerged_plant; forms_dense_mats_that_impede_navigation,_reduce_oxygen,_and_displace_native_species; management=herbicides,_biological_control_(grass_carp),_mechanical_removal
- **Evidence:** observational
- **Source:** Hydrilla invasion literature
- **Confidence:** high

### R-subaq-17
- **Subject:** taxon:Egeria densa and Elodea canadensis
- **Relationship:** INVASIVE_IN
- **Object:** place:non-native_regions
- **Qualifiers:** impact=these_species_are_common_invasive_aquatic_plants_in_many_regions; spread_by_aquarium_trade_and_boat_traffic
- **Evidence:** observational
- **Source:** aquatic plant invasion literature
- **Confidence:** high

### R-subaq-18
- **Subject:** taxon:Myriophyllum (watermilfoils)
- **Relationship:** INVASIVE_IN
- **Object:** place:non-native_regions
- **Qualifiers:** impact=some_species_are_invasive; form_dense_submerged_mats; management_difficult
- **Evidence:** observational
- **Source:** aquatic plant invasion literature
- **Confidence:** high

## Uses and conservation

### R-subaq-19
- **Subject:** taxon:Potamogeton and other_native_submerged_plants
- **Relationship:** USED_FOR
- **Object:** use:aquarium_plants_and_wetland_restoration
- **Qualifiers:** evidence_level=established_agronomic; products=aquarium_plants,_wetland_restoration_material; some_species_are_valued_in_native_aquatic_gardens
- **Evidence:** observational
- **Source:** aquatic plant uses literature
- **Confidence:** high

### R-subaq-20
- **Subject:** taxon:duckweeds
- **Relationship:** USED_FOR
- **Object:** use:animal_feed_and_biomass_production
- **Qualifiers:** evidence_level=established_agronomic; products=high-protein_animal_feed,_biofuel_feedstock,_phytoremediation; rapid_growth_makes_them_useful
- **Evidence:** observational
- **Source:** duckweed uses literature
- **Confidence:** high

### R-subaq-21
- **Subject:** taxon:submerged_aquatic_plants
- **Relationship:** THREATENED_BY
- **Object:** process:eutrophication_and_invasive_competition
- **Qualifiers:** drivers=nutrient_pollution_favors_some_species,_invasive_species_displace_natives,_habitat_degradation; many_native_species_are_threatened
- **Evidence:** observational
- **Source:** aquatic plant conservation literature
- **Confidence:** high

## Linked corpus documents

- `aquatic_floating_leaved_plants.md` — floating-leaved species
- `carnivorous_pinguicula_aldrovanda_utricularia.md` — carnivorous aquatics
- `seagrass_meadow.md` — marine aquatics
- `10_plant_ecology/` — freshwater ecosystems
- `11_plant_adaptations/` — aquatic adaptations
- `invasive_plants_examples.md` — aquatic invasives
- `17_conservation/` — wetland conservation
