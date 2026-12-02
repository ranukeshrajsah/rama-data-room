---
title: Relationship Records — Sugarcane Domestication in New Guinea and Southeast Asia
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_sugarcane
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_sugarcane.md
---

# Sugarcane Domestication in New Guinea and Island Southeast Asia

This cluster records the relationships of sugarcane (*Saccharum* spp., family Poaceae) domestication — a complex hybrid crop arising from interspecific hybridization among wild *Saccharum* species in New Guinea and island Southeast Asia, followed by intensive selection for high sucrose content and clonal propagation. Modern cultivars are complex hybrids of *S. officinarum*, *S. spontaneum*, *S. robustum*, and related species.

## Taxonomic placement

### R-sugarcane-01
- **Subject:** taxon:Saccharum_officinarum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** rank=species; note=primary_cultivated_species; complex_hybrid_origin
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Poaceae in Poales)
- **Confidence:** high

### R-sugarcane-02
- **Subject:** taxon:Poaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Complex hybrid origin

### R-sugarcane-03
- **Subject:** crop:Saccharum spp. (cultivated sugarcane)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Saccharum species (S. officinarum, S. spontaneum, S. robustum, S. barberi, S. sinense)
- **Qualifiers:** domestication_center=New_Guinea_and_island_Southeast_Asia; timing=approx_8,000-10,000_years_ago_for_early_domestication,_intensified_~2,000-4,000_years_ago; mechanism=inter-species_hybridization_plus_intense_selection_for_sucrose
- **Evidence:** comparative + archaeological
- **Source:** sugarcane domestication literature (Danaee-Davari et al. 2007; Paterson et al.)
- **Confidence:** high
- **Notes:** Sugarcane is among the most complex crop genomes; modern cultivars are allo/polyploid hybrids of multiple Saccharum species.

### R-sugarcane-04
- **Subject:** taxon:Saccharum_officinarum
- **Relationship:** HAS_TRAIT
- **Object:** trait:high_ploidy_and_complex_hybrid_genome
- **Qualifiers:** ploidy=highly_polyploid_(often_>100_chromosomes); note=inter-species_hybridization_created_complex_genome
- **Evidence:** comparative genomic
- **Source:** sugarcane genomics literature (Paterson et al.)
- **Confidence:** high

### R-sugarcane-05
- **Subject:** taxon:Saccharum_officinarum
- **Relationship:** HAS_TRAIT
- **Object:** trait:selection_for_high_sucrose_content_in_stem
- **Qualifiers:** product=juicy_sweet_stalk_rich_in_sucrose; contrast=wild_relatives_have_lower_sugar
- **Evidence:** comparative
- **Source:** sugarcane breeding literature
- **Confidence:** high

### R-sugarcane-06
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:clonal_propagation_via_stem_cuttings
- **Qualifiers:** mechanism=vegetative_propagation_of_stalk_segments; consequence=clonal_cultivars_persist
- **Evidence:** observational
- **Source:** sugarcane agronomy literature
- **Confidence:** high

## Uses and global spread

### R-sugarcane-07
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** USED_FOR
- **Object:** use:food_sweetener (sugar)
- **Qualifiers:** evidence_level=established_agronomic; products=sucrose_(table_sugar,_sweeteners); historically_critical_trade_commodity
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-sugarcane-08
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** USED_FOR
- **Object:** use:biofuel (ethanol)
- **Qualifiers:** evidence_level=established_agronomic; note=major_feedstock_for_bioethanol_(Brazil,_others)
- **Evidence:** observational
- **Source:** biofuel literature
- **Confidence:** high

### R-sugarcane-09
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** USED_FOR
- **Object:** use:animal_feed_and_bagasse_byproduct
- **Qualifiers:** products=bagasse_(fiberboard,_biofuel,_paper),_molasses,_,filter_cake
- **Evidence:** observational
- **Source:** sugarcane industry literature
- **Confidence:** high

### R-sugarcane-10
- **Subject:** crop:Saccharum spp.
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_subtropical_belts_globally
- **Qualifiers:** major_producers_Brazil,_India,_China,_Thailand,_Pakistan,_USA; note=spread_via_colonial_trade_routes
- **Evidence:** observational
- **Source:** crop statistics
- **Confidence:** high

## Photosynthesis and physiology

### R-sugarcane-11
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:C4_photosynthesis
- **Qualifiers:** note=sugarcane_is_highly_efficient_C4_grass; consequence=high_biomass_production_in_tropical_climates
- **Evidence:** comparative
- **Source:** `c4_photosynthesis_grasses.md` R-c4-09
- **Confidence:** high

### R-sugarcane-12
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:long_growth_cycle_and_perennial_or_semi-perennial_habit
- **Qualifiers:** note=crops_taken_as_multiple_harvests_(ratoon_cropping); 12-24_month_cycles_approx
- **Evidence:** observational
- **Source:** sugarcane agronomy literature
- **Confidence:** high

## Threats and breeding

### R-sugarcane-13
- **Subject:** taxon:Saccharum spp. (cultivated)
- **Relationship:** THREATENED_BY
- **Object:** process:pest_disease_and_climate_pressure
- **Qualifiers:** examples=sugarcane_borer,_rust,_smut,_froghopper_(huanglongbing_context); management=resistant_varieties,_biological_control
- **Evidence:** observational
- **Source:** sugarcane pathology literature
- **Confidence:** high

### R-sugarcane-14
- **Subject:** taxon:Saccharum spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:complex_genome_challenges_breeding
- **Qualifiers:** consequence=polyploidy_and_hybrid_origin_complicate_marker-assisted_breeding_and_genomic_analysis
- **Evidence:** comparative genomic
- **Source:** sugarcane genomics literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — sugar crops, tropical agriculture
- `c4_photosynthesis_grasses.md` — sugarcane as C4 crop
- `04_plant_evolution/` — polyploidy, hybrid speciation
- `25_datasets_and_catalogues/crop_species_catalogue.md`
