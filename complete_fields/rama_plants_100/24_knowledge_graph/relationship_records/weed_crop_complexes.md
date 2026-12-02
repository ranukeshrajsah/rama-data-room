---
title: Relationship Records — Weed Evolution and Crop–Weed Complexes
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: weed_crop_complexes
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/weed_crop_complexes.md
---

# Weed Evolution and Crop–Weed Complexes

This cluster records the relationships of **agricultural weeds** — plants that evolved weedy traits under cultivation — focusing on crop–weed complexes where crops and weeds are closely related (e.g., *Echinochloa* vs. rice, *Lolium* vs. wheat, *Amaranthus* vs. crops). Weeds are a major cause of yield loss and a model system for rapid evolution.

## Weed syndromes

### R-weed-01
- **Subject:** trait:agricultural_weeds
- **Relationship:** HAS_TRAIT
- **Object:** trait:weed_syndrome
- **Qualifiers:** traits=rapid_growth,_high_seed_production,_seed_dormancy_breakage,_herbicide_resistance,_mimicry_of_crop_life_cycle
- **Evidence:** comparative
- **Source:** weed science literature (Harlan; Warwick & Black)
- **Confidence:** high

### R-weed-02
- **Subject:** trait:agricultural_weeds
- **Relationship:** HAS_TRAIT
- **Object:** trait:herbicide_resistance_evolution
- **Qualifiers:** note=herbicide_resistance_evolved_repeatedly; glyphosate,_ALS_inhibitors,_and_other_modes_of_action_selected_for_resistance
- **Evidence:** observational
- **Source:** herbicide resistance literature
- **Confidence:** high

## Crop–weed complexes

### R-weed-03
- **Subject:** taxon:Echinochloa crus-galli (barnyardgrass)
- **Relationship:** HAS_TRAIT
- **Object:** trait:rice_weed_complex
- **Qualifiers:** note=wild_rice_relative_(Oryza)_and_graminaceous_weed_of_rice_fields; Echinochloa_is_major_rice_weed
- **Evidence:** comparative
- **Source:** weed-crop complex literature
- **Confidence:** high

### R-weed-04
- **Subject:** taxon:Lolium (ryegrasses)
- **Relationship:** HAS_TRAIT
- **Object:** trait:wheat_weed_complex
- **Qualifiers:** note=Lolium_rigidum_and_relatives_are_major_weeds_of_wheat; evolved_herbicide_resistance; see `domestication_barley.md` for_cereal_context
- **Evidence:** comparative
- **Source:** weed-crop complex literature
- **Confidence:** high

### R-weed-05
- **Subject:** taxon:Amaranthus (pigweeds)
- **Relationship:** HAS_TRAIT
- **Object:** trait:crop_weed_complex
- **Qualifiers:** note=Amaranthus_species_are_major_weeds_of_cotton,_soybean,_and_other_crops; glyphosate-resistant_biotypes_reported
- **Evidence:** comparative
- **Source:** weed science literature
- **Confidence:** high

### R-weed-06
- **Subject:** taxon:weedy_rice (Oryza sativa f. spontanea)
- **Relationship:** HAS_TRAIT
- **Object:** trait:de-domestication_or_ferrugineous_rice
- **Qualifiers:** note=weedy_rice_can_arise_from_cultivated_rice_by_de-domestication_(shattering,_dormancy_reversion); major_weed_in_Asia
- **Evidence:** comparative
- **Source:** de-domestication literature
- **Confidence:** high

## Evolutionary dynamics

### R-weed-07
- **Subject:** trait:agricultural_weeds
- **Relationship:** HAS_TRAIT
- **Object:** trait:rapid_evolution_under_selection
- **Qualifiers:** note=weeds_evolve_rapidly_due_to_intense_selection_pressure_from_tillage,_herbicides,_and_crop_competition; see `coevolution_pollinator_syndrome.md` for_parallel_evolutionary_dynamics
- **Evidence:** comparative
- **Source:** weed evolution literature
- **Confidence:** high

### R-weed-08
- **Subject:** trait:agricultural_weeds
- **Relationship:** THREATENED_BY
- **Object:** process:yield_loss
- **Qualifiers:** note=weeds_are_among_major_causes_of_crop_yield_loss_worldwide; see `14_agricultural_botany/`
- **Evidence:** observational
- **Source:** agricultural statistics
- **Confidence:** high

## Linked corpus documents

- `domestication_maize_teosinte.md` — crop-wild relative relationships
- `domestication_soybean.md` — crop weed context
- `14_agricultural_botany/` — weed management
- `04_plant_evolution/` — rapid evolution
- `crop_wild_relatives.md` — crop-weed-wild continuum
