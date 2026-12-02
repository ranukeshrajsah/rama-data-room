---
title: Relationship Records — Oil Palm Domestication in Africa
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_oil_palm
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_oil_palm.md
---

# Oil Palm Domestication in West Africa

This cluster records the relationships of oil palm (*Elaeis guineensis* Jacq., Arecaceae) — the world's highest-yielding oil crop — domesticated/exploited in West Africa, its spread to Southeast Asia where most production now occurs, hybridization with the American oil palm *Elaeis oleifera* for disease resistance, and its massive global economic and environmental footprint.

## Taxonomic placement

### R-oilpalm-01
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Arecaceae
- **Qualifiers:** rank=species; note=tropical_palm; highest_oil_yield_per_hectare_of_major_oil_crops
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Arecaceae in Arecales)
- **Confidence:** high

### R-oilpalm-02
- **Subject:** taxon:Arecaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Arecales
- **Qualifiers:** note=monotypic_order_of_palms
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-oilpalm-03
- **Subject:** taxon:Elaeis_oleifera
- **Relationship:** HAS_TRAIT
- **Object:** trait:American_oil_palm_relative
- **Qualifiers:** note=New_World_congener; source_of_disease_resistance_genes_hybridized_into_E._guineensis_cultivars
- **Evidence:** comparative
- **Source:** oil palm breeding literature
- **Confidence:** high

## Domestication and spread

### R-oilpalm-04
- **Subject:** crop:Elaeis_guineensis
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild West African oil palm populations
- **Qualifiers:** domestication_center=West_Africa; timing=approx_3,000-5,000_years_ago; note=semi-domesticated_for_centuries_before_modern_breeding
- **Evidence:** comparative + historical
- **Source:** oil palm history literature (Corley & Tinker)
- **Confidence:** high

### R-oilpalm-05
- **Subject:** crop:Elaeis_guineensis
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Southeast_Asia_(Indonesia,_Malaysia)
- **Qualifiers:** note=>80%_of_global_production_now_in_Indonesia_and_Malaysia; introduced_via_colonial_agriculture_19th-20th_c.; expansion_driven_by_palm_oil_demand
- **Evidence:** historical + observational
- **Source:** FAO statistics; crop history literature
- **Confidence:** high

### R-oilpalm-06
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:monoecious_dioecy_and_clonal_propagation
- **Qualifiers:** note=monoecious_palm_(male_and_female_flowers_on_same_plant); propagation=via_tissue_culture_or_seed; note=palm_oil_is_extracted_from_mesocarp_(fruit_pulp),_not_kernel
- **Evidence:** observational
- **Source:** oil palm biology literature
- **Confidence:** high

## Uses and environmental footprint

### R-oilpalm-07
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** USED_FOR
- **Object:** use:food (palm oil)
- **Qualifiers:** evidence_level=established_agronomic; note=~35-40%_of_global_vegetable_oil_production; used_in_food,_cosmetics,_biofuel
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-oilpalm-08
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** THREATENED_BY
- **Object:** process:oil_palm_diseases_and_deforestation
- **Qualifiers:** pathogens=Ganoderma_(basal_stem_rot),_oil_palm_wilt_(in_Africa); note=large-scale_expansion_linked_to_tropical_deforestation_and_biodiversity_loss
- **Evidence:** observational
- **Source:** oil palm pathology and land-use literature
- **Confidence:** high

### R-oilpalm-09
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:tropical_lowland_rainforest_habitat_requirement
- **Qualifiers:** climate=humid_tropical; rainfall_requirement=high; note=optimal_in_wet_equatorial_lowlands
- **Evidence:** observational
- **Source:** oil palm agronomy literature
- **Confidence:** high

### R-oilpalm-10
- **Subject:** taxon:Elaeis_guineensis
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=expected_for_palm; note=mycorrhizal_associations_reported_but_studied_less_than_other_crops
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** low
- **Notes:** Mycorrhizal colonization of oil palm is documented but less well characterized than for many tropical crops.

## Linked corpus documents

- `domestication_cassava.md` — tropical crop comparison
- `18_plant_geography/` — crop geography
- `17_conservation/` — deforestation impacts
- `25_datasets_and_catalogues/crop_species_catalogue.md`
