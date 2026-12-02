---
title: Relationship Records — Seed Dormancy in Woody Plants
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: seed_dormancy_nuts
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/seed_dormancy_nuts.md
---

# Seed Dormancy in Woody Plants

This cluster records the relationships of seed dormancy — the adaptive delay of germination — focusing on woody plants where dormancy mechanisms are diverse and ecologically important. Dormancy types include physiological, physical, morphological, and combinations thereof; temperate forest trees commonly show deep dormancy requiring cold stratification.

## Dormancy types

### R-dorm-01
- **Subject:** trait:seed_dormancy
- **Relationship:** INTERACTS_WITH
- **Object:** types:physiological,_physical,_morphological,_combinational
- **Qualifiers:** definition=viability_retained_but_germination_delayed_until_specific_conditions
- **Evidence:** direct-experimental
- **Source:** seed biology literature; corpus `09_plant_development_and_reproduction/seed`
- **Confidence:** high

### R-dorm-02
- **Subject:** taxon:temperate_woody_plants (e.g., oaks,_maples,_beeches,_cherries)
- **Relationship:** HAS_TRAIT
- **Object:** trait:physiological_dormancy
- **Qualifiers:** mechanism=embryo_maturation_and_after-ripening_required; often_combined_with_morphological
- **Evidence:** direct-experimental
- **Source:** forest seed biology literature
- **Confidence:** high

### R-dorm-03
- **Subject:** taxon:many_leguminous_plants
- **Relationship:** HAS_TRAIT
- **Object:** trait:physical_dormancy
- **Qualifiers:** mechanism=hard_seed_coat_prevents_water_impermeability; broken_by_scarification_or_heat
- **Evidence:** direct-experimental
- **Source:** legume seed literature
- **Confidence:** high

### R-dorm-04
- **Subject:** taxon:temperate_nuts (e.g., *Quercus*, *Juglans*, *Carya*, *Fagus*)
- **Relationship:** HAS_TRAIT
- **Object:** trait:masting_and_dormancy
- **Qualifiers:** pattern=irregular_bumper_crops_plus_dormancy; bet-hedging_against_predation_and_environment
- **Evidence:** observational
- **Source:** masting literature
- **Confidence:** high

## Dormancy release mechanisms

### R-dorm-05
- **Subject:** process:cold_stratification
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:temperate_woody_seeds
- **Qualifiers:** mechanism=prolonged_chilling_breaks_physiological_dormancy; mimics_winter_conditions
- **Evidence:** direct-experimental
- **Source:** stratification literature
- **Confidence:** high

### R-dorm-06
- **Subject:** process:warm_stratification
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:some_woody_seeds
- **Qualifiers:** mechanism=warm_moist_conditions_followed_by_chilling_for_double-dormant_species
- **Evidence:** direct-experimental
- **Source:** stratification literature
- **Confidence:** high

### R-dorm-07
- **Subject:** process:fire_or_heat
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:fire-adapted_seeds (e.g., some_Proteaceae,_Cistaceae)
- **Qualifiers:** mechanism=heat_breaks_physical_or_chemical_dormancy; smoke_compounds_also_stimulate_germination
- **Evidence:** direct-experimental
- **Source:** fire ecology literature
- **Confidence:** high

### R-dorm-08
- **Subject:** process:gibberellin_treatment
- **Relationship:** PERFORMS_PROCESS
- **Object:** taxon:dormant_seeds_(horticultural_practice)
- **Qualifiers:** application=GA3_treatment_breaks_or_reduces_dormancy_in_many_species
- **Evidence:** direct-experimental
- **Source:** seed treatment literature
- **Confidence:** high

## Ecological significance

### R-dorm-09
- **Subject:** trait:seed_dormancy
- **Relationship:** REGULATES
- **Object:** process:soil_seed_bank_persistence
- **Qualifiers:** function=dormant_seeds_accumulate_in_soil_buffering_against_bad_years_and_disturbance
- **Evidence:** observational + experimental
- **Source:** soil seed bank literature
- **Confidence:** high

### R-dorm-10
- **Subject:** trait:seed_dormancy
- **Relationship:** REGULATES
- **Object:** process:germination_timing
- **Qualifiers:** advantage=ensures_germination_during_favorable_season; prevents_premature_emergence
- **Evidence:** comparative
- **Source:** seed ecology literature
- **Confidence:** high

### R-dorm-11
- **Subject:** trait:seed_dormancy
- **Relationship:** REGULATES
- **Object:** trait:species_persistence
- **Qualifiers:** context=perennial_species_in_variable_environments; annuals_may_have_less_dormancy
- **Evidence:** comparative
- **Source:** life history literature
- **Confidence:** high

## Specific examples

### R-dorm-12
- **Subject:** taxon:Quercus (oaks)
- **Relationship:** HAS_TRAIT
- **Object:** trait:acorn_dormancy
- **Qualifiers:** mechanism=physiological_dormancy_in_embryo; some_species_have_morphological_component; recalcitrant_seeds
- **Evidence:** direct-experimental
- **Source:** oak seed biology literature
- **Confidence:** high

### R-dorm-13
- **Subject:** taxon:apple_and_cherry_(Malus,_Prunus)
- **Relationship:** HAS_TRAIT
- **Object:** trait:seed_dormancy_in_cultivated_species
- **Qualifiers:** note=cultivars_propagated_clonally_but_seeds_show_dormancy; stratification_required
- **Evidence:** direct-experimental
- **Source:** pomology literature
- **Confidence:** high

### R-dorm-14
- **Subject:** taxon:seeds_of_tropical_trees
- **Relationship:** HAS_TRAIT
- **Object:** trait:recalcitrant_dormancy
- **Qualifiers:** pattern=seeds_do_not_tolerate_drying; must_germinate_or_die; common_in_tropics
- **Evidence:** direct-experimental
- **Source:** tropical seed biology literature
- **Confidence:** high

## Applied implications

### R-dorm-15
- **Subject:** trait:seed_dormancy
- **Relationship:** USED_FOR
- **Object:** use:forestry_and_restoration_planning
- **Qualifiers:** applications=seed_orchards,_nursery_propagation,_restoration_species_selection,_ex_situ_conservation
- **Evidence:** observational
- **Source:** forestry literature; `17_conservation/ex_situ`
- **Confidence:** high

### R-dorm-16
- **Subject:** trait:seed_dormancy
- **Relationship:** THREATENS
- **Object:** trait:seed_bank_viability_under_climate_change
- **Qualifiers:** concern=warming_may_reduce_chilling_requirements_or_alter_stratification_effectiveness
- **Evidence:** model-based-inference
- **Source:** climate change and seed ecology literature
- **Confidence:** medium

## Linked corpus documents

- `09_plant_development_and_reproduction/seed` — seed development and dormancy
- `10_plant_ecology/` — soil seed banks, community dynamics
- `15_horticulture_and_forestry/` — propagation, nursery management
- `17_conservation/` — ex situ seed conservation
- `desert_ephemerals.md` (this folder) — desert seed dormancy
