---
title: Relationship Records — Arctic Peatlands and Carbon Storage
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: arctic_peatlands_carbon
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/arctic_peatlands_carbon.md
---

# Arctic Peatlands and Carbon Storage

This cluster records the relationships of **arctic and boreal peatlands** — waterlogged, acidic wetlands dominated by Sphagnum mosses and ericaceous shrubs — as massive carbon stores. Peatlands cover a small fraction of Earth's land surface but store a disproportionate share of soil carbon, and permafrost thaw threatens to release this carbon.

## Peatland formation and function

### R-peat-01
- **Subject:** trait:peatlands
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:carbon_sequestration
- **Qualifiers:** note=peatlands_accumulate_partially_decomposed_plant_matter_in_waterlogged_acidic_conditions; slow_decomposition_preserves_carbon; see `oak_forest_ecosystem.md`,_`mangrove_blue_carbon.md`
- **Evidence:** comparative
- **Source:** peatland biogeochemistry literature (Gorham; IUCN peatland report)
- **Confidence:** high

### R-peat-02
- **Subject:** taxon:Sphagnum (peat mosses)
- **Relationship:** DOMINATES
- **Object:** habitat:peatlands
- **Qualifiers:** note=Sphagnum_mosses_are_key_peat_formers; acidify_water_and_inhibit_decomposition; see `bromeliad_tank_nutrient.md` for_other_bryophyte-plant_interactions
- **Evidence:** comparative
- **Source:** peatland ecology literature
- **Confidence:** high

### R-peat-03
- **Subject:** trait:peatlands
- **Relationship:** HAS_TRAIT
- **Object:** trait:disproportionate_carbon_storage
- **Qualifiers:** note=peatlands_cover_~3%_of_land_but_store_~30%_of_soil_carbon_(estimates_vary); among_largest_carbon_stores_on_Earth
- **Evidence:** comparative + model-based-inference
- **Source:** peatland carbon literature
- **Confidence:** high

### R-peat-04
- **Subject:** trait:arctic_peatlands
- **Relationship:** GROWS_IN
- **Object:** habitat:permafrost_regions_and_boreal_zones
- **Qualifiers:** note=common_in_boreal_and_subarctic_regions; often_underlain_by_permafrost; waterlogged_and_acidic
- **Evidence:** observational
- **Source:** peatland geography literature
- **Confidence:** high

## Permafrost and carbon vulnerability

### R-peat-05
- **Subject:** trait:arctic_peatlands
- **Relationship:** THREATENED_BY
- **Object:** process:permafrost_thaw
- **Qualifiers:** note=warming_thaws_permafrost,_draining_peatlands_and_aerating_soils,_accelerating_decomposition_and_carbon_release; positive_feedback_with_climate_change
- **Evidence:** observational + model-based-inference
- **Source:** permafrost carbon literature
- **Confidence:** high

### R-peat-06
- **Subject:** process:permafrost_thaw
- **Relationship:** HAS_TRAIT
- **Object:** trait:carbon_climate_feedback
- **Qualifiers:** note=peat_carbon_release_could_amplify_global_warming; arctic_amplification_makes_this_region_vulnerable
- **Evidence:** model-based-inference
- **Source:** climate-carbon feedback literature
- **Confidence:** high

## Vegetation and biodiversity

### R-peat-07
- **Subject:** trait:peatlands
- **Relationship:** HAS_TRAIT
- **Object:** trait:plant_community_composition
- **Qualifiers:** note=Sphagnum_mosses,_ericaceous_shrubs_(Vaccinium,_Andromeda,_Ledum),_sedges,_and_carnivorous_plants_(Drosera,_Utricularia_in_nutrient-poor_peat); see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`,_`arctic_tundra_plants.md`
- **Evidence:** observational
- **Source:** peatland vegetation literature
- **Confidence:** high

### R-peat-08
- **Subject:** trait:peatlands
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:wetland_birds_and_invertebrates
- **Qualifiers:** note=important_habitat_for_wetland_birds,_insects,_and_other_wildlife; carbon_storage_and_biodiversity_are_linked
- **Evidence:** observational
- **Source:** peatland ecology literature
- **Confidence:** high

## Conservation

### R-peat-09
- **Subject:** trait:peatlands
- **Relationship:** THREATENED_BY
- **Object:** process:drainage_and_land_use_change
- **Qualifiers:** threats=agricultural_drainage,_forestry,_peat_extraction,_wildfire; note=drained_peatlands_emit_large_amounts_of_carbon
- **Evidence:** observational
- **Source:** peatland conservation literature
- **Confidence:** high

### R-peat-10
- **Subject:** trait:peatlands
- **Relationship:** HAS_TRAIT
- **Object:** trait:restoration_potential
- **Qualifiers:** note=rewetting_drained_peatlands_can_restore_carbon_sequestration; paludiculture_(wetland_agriculture)_as_alternative
- **Evidence:** observational
- **Source:** peatland restoration literature
- **Confidence:** high

## Linked corpus documents

- `arctic_tundra_plants.md` — Arctic tundra plants
- `alpine_slow_growth.md` — cold-adapted plants
- `mangrove_blue_carbon.md` — blue carbon comparison
- `10_plant_ecology/` — wetland ecosystems
- `17_conservation/` — peatland conservation
