---
title: "Relationship Records — Carnivorous Plants: Byblis, Drosophyllum, Genlisea"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/carnivorous_byblis_drosophyllum_genlisea.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: carnivorous_byblis_drosophyllum_genlisea
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Carnivorous Plants: Byblis, Drosophyllum, and Genlisea

This cluster records the relationships of three unusual carnivorous plants: **rainbow plants** (*Byblis* spp., family Byblidaceae — Australian/Andean), **dewy pine** (*Drosophyllum lusitanicum*, family Drosophyllaceae — Iberian endemic), and **corkscrew plants** (*Genlisea* spp., family Lentibulariaceae — sub-Saharan Africa and South America). These represent convergent evolution of carnivory with distinct trap types and biogeographic histories.

## Taxonomic placement

### R-carn3-01
- **Subject:** taxon:Byblis (rainbow plants)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Byblidaceae
- **Qualifiers:** rank=genus; note=~8_species_estimates_vary; Australia_and_Andes; closest_relatives_are_Lentibulariaceae_(butterworts,_bladderworts)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Byblidaceae taxonomy
- **Confidence:** high

### R-carn3-02
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Drosophyllaceae
- **Qualifiers:** rank=species; note=monotypic_genus_and_family; endemic_to_Iberian_Peninsula_(Spain/Portugal)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Drosophyllaceae taxonomy
- **Confidence:** high

### R-carn3-03
- **Subject:** taxon:Genlisea (corkscrew plants)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lentibulariaceae
- **Qualifiers:** rank=genus; note=~30_species_estimates_vary; sub-Saharan_Africa_and_South_America; same_family_as_Pinguicula_and_Utricularia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Lentibulariaceae taxonomy
- **Confidence:** high

## Byblis — sticky-leaved sundew relative

### R-carn3-04
- **Subject:** taxon:Byblis spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:glue-trap_leaves_with_stalked_glandular_hairs
- **Qualifiers:** structure=leaves_covered_in_sticky_glandular_trichomes; similar_to_Drosera_but_different_family; annual_or_perennial_herbs
- **Evidence:** observational
- **Source:** Byblis morphology literature
- **Confidence:** high

### R-carn3-05
- **Subject:** taxon:Byblis spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:passive_glue_trapping_and_digestion
- **Qualifiers:** mechanism=insects_stick_to_glands_and_are_digested_by_enzymes; trap_is_passive_(no_movement); similar_to_Drosera_but_less_active
- **Evidence:** direct-experimental
- **Source:** Byblis physiology literature
- **Confidence:** high

### R-carn3-06
- **Subject:** taxon:Byblis spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:Australian_heathlands_and_sandy_soils; Andean_paramo_and_cloud_forests
- **Qualifiers:** range=Australia_(mostly_western)_and_South_American_Andes; habitat=nutrient-poor_sandy_or_peaty_soils
- **Evidence:** observational
- **Source:** Byblis ecology literature
- **Confidence:** high
- **Notes:** Byblis has a disjunct distribution — Australia and the Andes — suggesting ancient vicariance or long-distance dispersal.

### R-carn3-07
- **Subject:** taxon:Byblis spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees_and_flies
- **Qualifiers:** mechanism=small_flowers_on_scapes; insect_pollination; not_self-compatible_in_all_species
- **Evidence:** observational
- **Source:** Byblis pollination literature
- **Confidence:** medium

## Drosophyllum lusitanicum — dewy pine

### R-carn3-08
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** HAS_TRAIT
- **Object:** trait:glue-trap_leaves_with_long_stalked_glands_and_rolling_action
- **Qualifiers:** structure=leaves_have_sticky_glands_and_can_roll_inward_to_trap_prey; unique_mechanism_among_glue_traps; shrub_or_subshrub_form
- **Evidence:** direct-experimental
- **Source:** Drosophyllum morphology literature
- **Confidence:** high

### R-carn3-09
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:active_glue_trapping_with_leaf_rolling
- **Qualifiers:** mechanism=glands_secrete_sticky_glue; leaves_roll_inward_when_prey_is_caught_to_enclose_and_digest; more_active_than_Byblis
- **Evidence:** direct-experimental
- **Source:** Drosophyllum physiology literature
- **Confidence:** high

### R-carn3-10
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** GROWS_IN
- **Object:** habitat:Iberian_Peninsula_sandy_-soils_and_dry_rocky_slopes
- **Qualifiers:** range=endemic_to_Spain_and_Portugal; habitat=acidic_sandy_soils_in_maquis_and_dry_areas; unusual_carnivorous_plant_of_dry_habitats
- **Evidence:** observational
- **Source:** Drosophyllum ecology literature
- **Confidence:** high
- **Notes:** Drosophyllum is unusual because it grows in relatively dry habitats — carnivory may help capture prey in nutrient-poor_sandy_soils rather than wet bogs.

### R-carn3-11
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bees_and_flies
- **Qualifiers:** mechanism=fragrant_white_flowers; insect_pollination; self-compatible_in_some_cases
- **Evidence:** observational
- **Source:** Drosophyllum pollination literature
- **Confidence:** medium

## Genlisea — corkscrew plants

### R-carn3-12
- **Subject:** taxon:Genlisea spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:corkscrew-shaped_underground_traps
- **Qualifiers:** structure=modified_leaves_form_underground_tubular_traps_with_inward-pointing_hairs_that_channel_microfauna_into_digestion_chamber; unique_trap_type_among_carnivorous_plants
- **Evidence:** direct-experimental (microscopy studies)
- **Source:** Genlisea morphology literature
- **Confidence:** high
- **Notes:** Genlisea traps are entirely underground — they capture microscopic soil organisms including protozoa, rotifers, and nematodes.

### R-carn3-13
- **Subject:** taxon:Genlisea spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:underground_carnivory_on_microfauna
- **Qualifiers:** mechanism=trap_opens_at_soil_surface; microfauna_enter_and_are_guided_downward_by_hairs; digestion_occurs_in_lower_chamber; function=obtain_N_and_P_from_microscopic_prey
- **Evidence:** direct-experimental
- **Source:** Genlisea physiology literature
- **Confidence:** high

### R-carn3-14
- **Subject:** taxon:Genlisea spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:wetlands_and_moist_soils_of_sub-Saharan_Africa_and_South_America
- **Qualifiers:** range=sub-Saharan_Africa_(especially_tropical_west_Africa)_and_South_America_(especially_Brazil); habitat=wet_soils,_marshes,_wetlands
- **Evidence:** observational
- **Source:** Genlisea ecology literature
- **Confidence:** high

### R-carn3-15
- **Subject:** taxon:Genlisea spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:tiny_flower_and_self-pollination
- **Qualifiers:** note=flowers_are_tiny_and_often_cleistogamous_(self-pollinating); some_species_have_showier_flowers; reproductive_biology_varies
- **Evidence:** observational
- **Source:** Genlisea reproductive biology literature
- **Confidence:** medium

## Comparative carnivory and evolution

### R-carn3-16
- **Subject:** taxon:Byblis, Drosophyllum, Genlisea
- **Relationship:** HAS_TRAIT
- **Object:** trait:carnivory_as_independent_evolutionary_origins
- **Qualifiers:** convergence=carnivory_evolved_independently_in_three_families; trap_types=sticky_leaves_(Byblis,_Drosophyllum),_underground_tubular_traps_(Genlisea); all_obtain_N_and_P_in_nutrient-poor_soils
- **Evidence:** comparative phylogenetic
- **Source:** carnivorous plant evolution literature
- **Confidence:** high

### R-carn3-17
- **Subject:** taxon:Genlisea and Byblis
- **Relationship:** BELONGS_TO
- **Object:** clade:Lentibulariaceae_and_relatives
- **Qualifiers:** note=Genlisea_is_in_Lentibulariaceae_with_Pinguicula_and_Utricularia; Byblis_is_in_adjacent_Byblidaceae; carnivory_evolved_multiple_times_in_this_clade
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV; carnivorous plant phylogeny literature
- **Confidence:** high

## Conservation

### R-carn3-18
- **Subject:** taxon:Drosophyllum lusitanicum
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_collection
- **Qualifiers:** drivers=land_clearing,_fire,_horticultural_collection; conservation_status=protected_in_Spain_and_Portugal
- **Evidence:** observational
- **Source:** Iberian conservation literature
- **Confidence:** high

### R-carn3-19
- **Subject:** taxon:Byblis and Genlisea spp.
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_collection
- **Qualifiers:** drivers=wetland_drainage,_habitat_degradation,_horticultural_collection; note=many_species_have_limited_ranges
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

## Linked corpus documents

- `sundew_nutrient_capture.md` — Drosera sundews
- `carnivorous_cephalotus_roridula.md` — other carnivorous plants
- `carnivorous_darlingtonia_heliamphora.md` — pitcher plants
- `11_plant_adaptations/` — carnivory adaptations
- `17_conservation/` — carnivorous plant conservation
