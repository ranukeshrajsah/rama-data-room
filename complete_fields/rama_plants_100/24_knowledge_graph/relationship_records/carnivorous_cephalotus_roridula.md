---
title: "Relationship Records — Carnivorous Plants: Cephalotus and Roridula"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/carnivorous_cephalotus_roridula.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: carnivorous_cephalotus_roridula
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Carnivorous Plants: Cephalotus and Roridula

This cluster records the relationships of two unusual carnivorous plants: **Albany pitcher plant** (*Cephalotus follicularis*, family Cephalotaceae) — the only pitcher plant in Australia and one of the few with a bilobed leaf (one photosynthetic, one trapping) — and **Roridula** (*Roridula gorgonias* and *R. dentata*, family Roridulaceae) — a South African carnivorous shrub with an extraordinary mutualism with assassin bugs. Also covered: *Triphyophyllum peltatum* (Dioncophyllaceae), another unusual carnivorous vine.

## Taxonomic placement

### R-carn2-01
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cephalotaceae
- **Qualifiers:** rank=species; note=monotypic_genus_and_family; endemic_to_southwestern_Australia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Cephalotales in Rosids)
- **Confidence:** high

### R-carn2-02
- **Subject:** taxon:Roridula (R. gorgonias and R. dentata)
- **Relationship:** BELONGS_TO
- **Object:** taxon:Roridulaceae
- **Qualifiers:** rank=genus; note=monotypic_family_with_2_species; endemic_to_South_African_karoo_and_fynbos
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Roridulaceae taxonomy
- **Confidence:** high

### R-carn2-03
- **Subject:** taxon:Triphyophyllum peltatum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Dioncophyllaceae
- **Qualifiers:** rank=species; note=monotypic_genus; West_African_tropical_liana; carnivory_is_facultative_and_heterophyllous
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Dioncophyllaceae taxonomy
- **Confidence:** high

## Cephalotus follicularis — bilobed leaf system

### R-carn2-04
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** HAS_TRAIT
- **Object:** trait:bilobed_leaf_with_photosynthetic_and_carnivorous_lobes
- **Qualifiers:** structure=each_leaf_has_flat_photosynthetic_upper_lobe_and_pitched_trapping_lower_lobe; unique_among_carnivorous_plants; lobes_can_be_lost_independently
- **Evidence:** observational
- **Source:** Cephalotus morphology literature
- **Confidence:** high

### R-carn2-05
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:pitfall_trapping_with_digestive_fluid
- **Qualifiers:** mechanism=lower_lobe_forms_jug-shaped_pitfall_with_waxed_zone_and_fluids; prey_slips_in,_drowns,_and_is_digested; upper_lobe_photosynthesizes_normally
- **Evidence:** direct-experimental
- **Source:** Cephalotus physiology literature
- **Confidence:** high

### R-carn2-06
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** GROWS_IN
- **Object:** habitat:southwestern_Australia_heathland_and_boggy_sands
- **Qualifiers:** range=endemic_to_area_near_Albany,_Western_Australia; habitat=nutrient-poor_sandy_heathlands_and_bogs
- **Evidence:** observational
- **Source:** Cephalotus ecology literature
- **Confidence:** high

### R-carn2-07
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** POLLINATED_BY
- **Object:** fauna:flies_(especially_small_flies)
- **Qualifiers:** mechanism=small_red_flowers_on_long_scapes; flies_visit_and_transfer_pollen; not_a_trap_flower
- **Evidence:** observational
- **Source:** Cephalotus pollination literature
- **Confidence:** medium

## Roridula — glue trap with insect mutualism

### R-carn2-08
- **Subject:** taxon:Roridula gorgonias and R. dentata
- **Relationship:** HAS_TRAIT
- **Object:** trait:glue-trap_leaves_with_long_stalked_glands
- **Qualifiers:** structure=leaves_have_long-stalked_glandular_trichomes_secreting_sticky_glue; similar_to_Drosera_but_different_family; shrub_or_subshrub_form
- **Evidence:** observational
- **Source:** Roridula morphology literature
- **Confidence:** high

### R-carn2-09
- **Subject:** taxon:Roridula gorgonias
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:assassin_bugs_(Pameridea species)
- **Qualifiers:** mechanism=bugs_live_on_leaves_and_feed_on_trapped_insects; bugs_help_digest_and_absorb_nutrients,_then_excrete_waste_on_leaves_that_plant_absorbs; mutualism_between_carnivorous_plant_and_insect
- **Evidence:** direct-experimental (field observations)
- **Source:** Roridula-Pameridea literature (Ellis & Midgley)
- **Confidence:** high
- **Notes:** This is one of the most unusual plant-insect interactions — a carnivorous plant that hosts an insect "partner" that helps process prey.

### R-carn2-10
- **Subject:** taxon:Roridula gorgonias
- **Relationship:** GROWS_IN
- **Object:** habitat:South_African_karoo_and_fynbos
- **Qualifiers:** range=southwestern_South_Africa; habitat=nutrient-poor_sandy_soils_in_karoo_and_fynbos_vegetation
- **Evidence:** observational
- **Source:** Roridula ecology literature
- **Confidence:** high

### R-carn2-11
- **Subject:** taxon:Roridula
- **Relationship:** HAS_TRAIT
- **Object:** trait:partial_my corrhizal_association
- **Qualifiers:** note=Roridula_forms_some_my corrhizal_relationships_despite_carnivory; carnivory_and_my corrhiza_are_complementary
- **Evidence:** direct-experimental
- **Source:** carnivorous plant mycorrhiza literature
- **Confidence:** medium

## Triphyophyllum peltatum — heterophyllous carnivory

### R-carn2-12
- **Subject:** taxon:Triphyophyllum peltatum
- **Relationship:** HAS_TRAIT
- **Object:** trait:heterophylly_with_carnivorous_and_non-carnivorous_leaves
- **Qualifiers:** mechanism=juvenile_leaves_can_be_carnivorous_glue_traps; adult_leaves_are_peltate_(shield-shaped)_and_non-carnivorous; carnivory_is_facultative_and_developmentally_regulated
- **Evidence:** direct-experimental
- **Source:** Triphyophyllum literature (Luken)
- **Confidence:** high

### R-carn2-13
- **Subject:** taxon:Triphyophyllum peltatum
- **Relationship:** GROWS_IN
- **Object:** habitat:West_African_tropical_rainforest_understory
- **Qualifiers:** range=West_Africa_(Liberia_to_Cameroon); habitat=tropical_lowland_forest_understory_on_nutrient-poor_soils
- **Evidence:** observational
- **Source:** Triphyophyllum ecology literature
- **Confidence:** high

### R-carn2-14
- **Subject:** taxon:Triphyophyllum peltatum
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:glue-trap_carnivory_with_digestion
- **Qualifiers:** mechanism=juvenile_leaves_have_sticky_glands; caught_insects_are_digested; adult_life_stage_may_not_need_carnivory
- **Evidence:** direct-experimental
- **Source:** Triphyophyllum physiology literature
- **Confidence:** medium

## Comparative carnivory

### R-carn2-15
- **Subject:** taxon:Cephalotus_follicularis, Roridula, Triphyophyllum
- **Relationship:** HAS_TRAIT
- **Object:** trait:carnivory_as_nutrient_acquisition_strategy
- **Qualifiers:** convergence=carnivory_evolved_independently_in_each; function=obtain_N_and_P_in_nutrient-poor_habitats; trap_types=pitfall_(Cephalotus),_glue_(Roridula,_Triphyophyllum)
- **Evidence:** comparative
- **Source:** carnivorous plant evolution literature
- **Confidence:** high

### R-carn2-16
- **Subject:** taxon:Roridula and Triphyophyllum
- **Relationship:** HAS_TRAIT
- **Object:** trait:facultative_or_context-dependent_carnivory
- **Qualifiers:** note=Roridula_may_not_always_catch_prey; Triphyophyllum_switches_to_non-carnivorous_adult_leaves; carnivory_is_not_always_essential
- **Evidence:** direct-experimental
- **Source:** carnivorous plant ecology literature
- **Confidence:** high

## Conservation

### R-carn2-17
- **Subject:** taxon:Cephalotus follicularis
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_collection
- **Qualifiers:** drivers=land_clearing,_horticultural_collection,_fire; conservation_status=protected_in_Western_Australia
- **Evidence:** observational
- **Source:** Australian conservation literature
- **Confidence:** high

### R-carn2-18
- **Subject:** taxon:Roridula and Triphyophyllum
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_overcollection
- **Qualifiers:** drivers=habitat_degradation,_horticultural_trade; note=Roridula_is_rare_and_localized; Triphyophyllum_has_limited_range
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

## Linked corpus documents

- `sundew_nutrient_capture.md` — other glue-trap sundews
- `nepenthes_digestion.md` — pitcher plants
- `sarracenia_fluid_digest.md` — Sarracenia pitchers
- `carnivorous_darlingtonia_heliamphora.md` — other pitcher plants
- `11_plant_adaptations/` — carnivory as adaptation
