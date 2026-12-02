---
title: Relationship Records — Cassava Domestication in South America
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_cassava
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_cassava.md
---

# Cassava Domestication in the Neotropics

This cluster records the relationships of cassava (*Manihot esculenta* Crantz, family Euphorbiaceae) domestication in Amazonia and possibly the dry forests of southwestern Amazonia/Andean foothills, its dual "sweet" and "bitter" forms, cyanogenic glucoside defenses, clonal propagation, and its role as a staple for hundreds of millions of people in the tropics.

## Taxonomic placement and wild progenitor

### R-cassava-01
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** BELONGS_TO
- **Object:** taxon:Euphorbiaceae
- **Qualifiers:** rank=species; note=major_root_crop_of_tropics
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Euphorbiaceae in Malpighiales)
- **Confidence:** high

### R-cassava-02
- **Subject:** taxon:Euphorbiaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Malpighiales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-cassava-03
- **Subject:** crop:Manihot_esculenta
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Manihot species (likely M. esculenta subsp. flabellifolia or related wild forms)
- **Qualifiers:** domestication_center=South_America_(Amazonia_or_dry_forest_regions_debated); timing=approx_8,000-10,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** cassava domestication literature (Olsen & Schaal; Olsen & Legg)
- **Confidence:** medium
- **Notes:** Progenitor and center remain debated; molecular evidence supports Amazonian origin with possible secondary domestication centers.

### R-cassava-04
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_subtropical_lowlands
- **Qualifiers:** climate=tropical; note=tolerates_acidic_soils_and_marginal_lands_better_than_many_crops
- **Evidence:** observational
- **Source:** cassava agronomy literature
- **Confidence:** high

## Domestication syndrome and propagation

### R-cassava-05
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:starch-rich_tuberous_root (modified storage root)
- **Qualifiers:** product=primary_carbohydrate_source; high_caloric_density_per_hectare
- **Evidence:** comparative
- **Source:** cassava physiology literature
- **Confidence:** high

### R-cassava-06
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:cyanogenic_glucosides (linamarin and lotaustralin)
- **Qualifiers:** note=defensive_compounds_released_as_cyanide_on_crushing; wild_relatives_highly_toxic; "sweet"vs"bitter"forms_vary_in_content
- **Evidence:** comparative biochemical
- **Source:** cassava chemistry literature; `17_plant_defense`
- **Confidence:** high

### R-cassava-07
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:clonal_propagation_via_stem_cuttings
- **Qualifiers:** mechanism=vegetative_cuttings; consequence=landraces_are_clonal_lineages_with_unique_trait_combinations
- **Evidence:** observational
- **Source:** cassava agronomy literature
- **Confidence:** high

### R-cassava-08
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:sweet_vs_bitter_divergence
- **Qualifiers:** sweet=low_cyanide,_can_be_eaten_with_minimal_processing; bitter=high_cyanide,_requires_extensive_processing; both_domesticated
- **Evidence:** comparative
- **Source:** cassava domestication literature
- **Confidence:** high
- **Notes:** The sweet/bitter distinction is a major ethnobotanical and agronomic division.

## Uses and global spread

### R-cassava-09
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; products=flour,_tapioca,_cassava_bread,_fufu; staple_for_~800-900_million_people_in_tropics (approx)
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-cassava-10
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** USED_FOR
- **Object:** use:industrial (starch, bioethanol, glue)
- **Qualifiers:** evidence_level=established_agronomic; note=tapioca_starch_major_export_product
- **Evidence:** observational
- **Source:** FAO statistics; industrial botany
- **Confidence:** high

### R-cassava-11
- **Subject:** crop:Manihot_esculenta
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_Africa_Asia_Latin_America
- **Qualifiers:** note=major_crop_in_Nigeria,_DRC,_Thailand,_Brazil,_Indonesia; introduced_via_Atlantic_slave_trade_and_colonial_routes
- **Evidence:** historical + observational
- **Source:** crop history literature
- **Confidence:** high

## Processing and food safety

### R-cassava-12
- **Subject:** taxon:Manihot_esculenta (bitter forms)
- **Relationship:** HAS_TRAIT
- **Object:** trait:requires_processing_to_remove_cyanide
- **Qualifiers:** methods=grating,_fermentation,_sun-drying,_boiling,_pressing; inadequately_processed_bitter_cassava_causes_konzo_(neurological_disease)
- **Evidence:** observational + clinical
- **Source:** cassava food safety literature
- **Confidence:** high
- **Notes:** Konzo is a documented neurological disorder from chronic cyanide exposure in inadequately processed bitter cassava.

### R-cassava-13
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** HAS_TRAIT
- **Object:** trait:drought_tolerance_and_low_input_requirement
- **Qualifiers:** note=grows_on_marginal_soils_where_other_crops_fail; consequence=food_security_crop_in_subsistence_agriculture
- **Evidence:** observational
- **Source:** cassava agronomy literature
- **Confidence:** high

## Threats and conservation

### R-cassava-14
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** THREATENED_BY
- **Object:** process:cassava_mosaic_disease_and_brown_streak_disease
- **Qualifiers:** pathogens=viruses_(cassava_mosaic_virus,_Cassava_brown_streak_virus); impact=major_yield_losses_in_Africa
- **Evidence:** observational
- **Source:** cassava pathology literature
- **Confidence:** high

### R-cassava-15
- **Subject:** taxon:Manihot_esculenta
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=typical_of_euphorbiaceae; note=AM_associations_may_enhance_phosphorus_uptake
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

## Linked corpus documents

- `14_agricultural_botany/` — tropical root crops
- `04_plant_evolution/` — clonal crops, domestication
- `17_plant_defense/` — cyanogenic glucosides
- `25_datasets_and_catalogues/crop_species_catalogue.md`
