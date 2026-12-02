---
title: Relationship Records — Seagrass Meadows and Marine Plant Ecosystems
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: seagrass_meadow
biological_scale: ecosystem
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/seagrass_meadow.md
---

# Seagrass Meadows: Marine Flowering Plant Ecosystems

This cluster records the relationships of seagrasses — the only fully marine flowering plants — and their meadow ecosystems. Seagrasses evolved from terrestrial angiosperm ancestors and recolonized the sea multiple times; they are not algae but true monocots (order Alismatales) that returned to marine life.

## Evolutionary context

### R-seagrass-01
- **Subject:** taxon:seagrasses
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:terrestrial_angiosperm_ancestors
- **Qualifiers:** timing=multiple_independent_returns_to_marine_life_since_Cretaceous; families=Zosteraceae,_Posidoniaceae,_Cymodoceaceae,_Hydrocharitaceae,_Ruppiaceae
- **Evidence:** comparative (molecular phylogenetics)
- **Source:** seagrass evolution literature; corpus `04_plant_evolution`
- **Confidence:** high

### R-seagrass-02
- **Subject:** taxon:seagrasses
- **Relationship:** BELONGS_TO
- **Object:** clade:monocots (order Alismatales)
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-seagrass-03
- **Subject:** taxon:seagrasses
- **Relationship:** HAS_TRAIT
- **Object:** trait:fully_marine_lifestyle
- **Qualifiers:** adaptations=submerged_leaves,_salt_tolerance,_hydrophilous_pollination,_submerged_germination
- **Evidence:** direct-experimental + comparative
- **Source:** seagrass biology literature
- **Confidence:** high

## Adaptations to marine life

### R-seagrass-04
- **Subject:** taxon:seagrasses
- **Relationship:** HAS_TRAIT
- **Object:** trait:submerged_aquatic_leaves
- **Qualifiers:** morphology=ribbon-like_leaves_adapted_to_water; reduced_cuticle_and_stomata
- **Evidence:** observational
- **Source:** seagrass morphology literature
- **Confidence:** high

### R-seagrass-05
- **Subject:** taxon:seagrasses
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:hydrophilous_pollination
- **Qualifiers:** mechanism=pollen_released_into_water_or_carried_by_currents_or_animals; no_showy_flowers
- **Evidence:** direct-experimental
- **Source:** seagrass pollination literature
- **Confidence:** high

### R-seagrass-06
- **Subject:** taxon:seagrasses
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_tolerance_and_osmoregulation
- **Qualifiers:** mechanisms=salt_exclusion,_osmotic_adjustment,_ion_regulation
- **Evidence:** direct-experimental
- **Source:** seagrass physiology literature
- **Confidence:** high

### R-seagrass-07
- **Subject:** taxon:seagrasses
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:submerged_photosynthesis
- **Qualifiers:** adaptations=chloroplast_positioning,_light_capture_optimization,_carbon_concentrating_mechanisms_in_some_species
- **Evidence:** direct-experimental
- **Source:** seagrass photosynthesis literature
- **Confidence:** high

## Ecosystem functions

### R-seagrass-08
- **Subject:** taxon:seagrasses
- **Relationship:** PROVIDES_HABITAT_FOR
- **Object:** fauna:marine_biodiversity (fish,_crustaceans,_molluscs,_turtles,_dugongs)
- **Qualifiers:** function=nursery_habitat_and_foraging_ground; "blue carbon"_storage
- **Evidence:** observational
- **Source:** seagrass ecology literature
- **Confidence:** high

### R-seagrass-09
- **Subject:** taxon:seagrasses
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:coastal_protection_and_sediment_stabilization
- **Qualifiers:** mechanism=root_mat_holds_sediment; attenuates_wave_energy
- **Evidence:** observational + modeling
- **Source:** coastal ecology literature
- **Confidence:** high

### R-seagrass-10
- **Subject:** taxon:seagrasses
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:carbon_sequestration
- **Qualifiers:** rate=high_per_unit_area; storage=sediment_trapping_plus_biomass; "blue carbon" ecosystem
- **Evidence:** observational + modeling
- **Source:** blue carbon literature
- **Confidence:** high
- **Notes:** Seagrass meadows store carbon at high rates per area; estimates vary by region and method.

### R-seagrass-11
- **Subject:** taxon:seagrasses
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_cycling_and_water_filtration
- **Qualifiers:** function=absorbs_excess_nutrients_and_traps_sediments_improving_water_quality
- **Evidence:** observational
- **Source:** seagrass ecosystem services literature
- **Confidence:** high

### R-seagrass-12
- **Subject:** taxon:seagrasses
- **Relationship:** GROWS_IN
- **Object:** habitat:shallow_marine_coastal_waters
- **Qualifiers:** depth=from_intertidal_to_tens_of_meters_depending_on_clarity; globally_tropical_to_temperate
- **Evidence:** observational
- **Source:** seagrass biogeography literature
- **Confidence:** high

## Distribution and diversity

### R-seagrass-13
- **Subject:** taxon:seagrasses
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_coastal_waters
- **Qualifiers:** diversity_centers=tropical_and_subtropical_Indo-Pacific; also_Mediterranean_and_temperate_regions
- **Evidence:** observational
- **Source:** seagrass distribution literature
- **Confidence:** high

### R-seagrass-14
- **Subject:** taxon:Posidonia_oceanica (Mediterranean seagrass)
- **Relationship:** DOMINATES
- **Object:** habitat:Mediterranean_seagrass_meadows
- **Qualifiers:** characteristic=large_ancient_clonal_colonies; some_estimated_millions_of_years_old
- **Evidence:** observational
- **Source:** Posidonia literature
- **Confidence:** high
- **Notes:** Posidonia meadows can be extremely old clonal systems; age estimates vary.

## Threats and conservation

### R-seagrass-15
- **Subject:** taxon:seagrasses
- **Relationship:** THREATENED_BY
- **Object:** process:coastal_development_pollution_and_climate_change
- **Qualifiers:** drivers=anchor_damage,_dredging,_nutrient_pollution,_warming,_sea_level_rise,_destructive_fishing
- **Evidence:** observational
- **Source:** seagrass conservation literature
- **Confidence:** high

### R-seagrass-16
- **Subject:** taxon:seagrasses
- **Relationship:** THREATENED_BY
- **Object:** process:seagrass_dieback_events
- **Qualifiers:** context=widespread_meadow_losses_documented_in_many_regions_since_1980s
- **Evidence:** observational
- **Source:** seagrass monitoring literature
- **Confidence:** high

### R-seagrass-17
- **Subject:** taxon:seagrasses
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:fisheries_support_and_food_security
- **Qualifiers:** support=fish_nurseries_important_for_commercial_and_subsistence_fisheries
- **Evidence:** observational
- **Source:** fisheries ecology literature
- **Confidence:** high

## Comparative context

### R-seagrass-18
- **Subject:** taxon:seagrasses
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:seagrass_microbiome
- **Qualifiers:** role=root_and_rhizosphere_microbes_aid_nutrient_uptake_and_protection
- **Evidence:** observational + molecular
- **Source:** seagrass microbiome literature
- **Confidence:** medium

## Linked corpus documents

- `10_plant_ecology/` — marine ecosystems, blue carbon
- `04_plant_evolution/` — secondary marine colonization
- `11_plant_adaptations/` — aquatic plant adaptations
- `17_conservation/` — seagrass restoration
- `09_plant_development_and_reproduction/` — hydrophilous pollination
