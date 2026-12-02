---
title: Relationship Records — Sorghum Domestication in Africa
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_sorghum
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_sorghum.md
---

# Sorghum Domestication in Africa

This cluster records the relationships of sorghum (*Sorghum bicolor* (L.) Moench, Poaceae) domestication in the African Sahel and its spread to India, China, and the Americas. Sorghum is a C4 cereal with exceptional drought tolerance, serving as grain food, forage, sweet syrup, and biofuel feedstock — the fifth most important cereal crop globally.

## Taxonomic placement

### R-sorghum-01
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** rank=species; note=major_C4_cereal; approx_cultivars=thousands
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Poaceae in Poales)
- **Confidence:** high

### R-sorghum-02
- **Subject:** taxon:Poaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Poales
- **Qualifiers:** note=grasses; includes major_cereals
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-sorghum-03
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** HAS_TRAIT
- **Object:** trait:C4_photosynthesis
- **Qualifiers:** note=NADP-ME_subtype_C4; see `c4_photosynthesis_grasses.md`
- **Evidence:** comparative
- **Source:** C4 photosynthesis literature
- **Confidence:** high

### R-sorghum-04
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** HAS_TRAIT
- **Object:** trait:drought_tolerance
- **Qualifiers:** mechanism=deep_rooting,_C4_water_efficiency,_wax-coated_leaves; consequence=major_crop_in_semi-arid_regions
- **Evidence:** comparative + observational
- **Source:** sorghum physiology literature
- **Confidence:** high

## Domestication and spread

### R-sorghum-05
- **Subject:** crop:Sorghum_bicolor
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Sorghum bicolor subsp. verticilliflorum (and possibly other wild Sorghum)
- **Qualifiers:** domestication_center=African_Sahel_(Sudan-Ethiopia region); timing=approx_3,000-5,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** sorghum domestication literature (Mann et al.; Vavilov centers)
- **Confidence:** high

### R-sorghum-06
- **Subject:** crop:Sorghum_bicolor
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_subtropical_tropics
- **Qualifiers:** note=introduced_to_India_~1,000-2,000_BP,_China,_Americas_via_slave_trade_and_colonial_routes; now_major_in_US_(Great_Plains),_Australia,_Brazil
- **Evidence:** historical
- **Source:** crop history literature
- **Confidence:** high

### R-sorghum-07
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** HAS_TRAIT
- **Object:** trait:multiple_use_forms
- **Qualifiers:** forms=grain_(whole_or_ground),_sweet_sorghum_(syrup),_forage,_silage,_biofuel_feedstock; note=landraces_selected_for_different_uses
- **Evidence:** observational
- **Source:** sorghum agronomy literature
- **Confidence:** high

## Uses and threats

### R-sorghum-08
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=major_staple_in_Sahel_and_South_Asia; also_used_for_traditional_beer_(e.g._African_sorghum_beer)
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-sorghum-09
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** USED_FOR
- **Object:** use:forage_and_biofuel
- **Qualifiers:** evidence_level=established_agronomic; note=major_forage_cereal_in_US_and_Australia; feedstock_for_cellulosic_ethanol_research
- **Evidence:** observational
- **Source:** FAO statistics; bioenergy literature
- **Confidence:** high

### R-sorghum-10
- **Subject:** taxon:Sorghum_bicolor
- **Relationship:** THREATENED_BY
- **Object:** process:sorghum_diseases_and_parasites
- **Qualifiers:** pathogens=fungi_(Fusarium,_anthracnose),_insects_(stem_borer,_shoot_fly); note=Striga_parasitism_in_Africa
- **Evidence:** observational
- **Source:** sorghum pathology literature; `parasitic_orebanche_striga.md`
- **Confidence:** high

## Linked corpus documents

- `c4_photosynthesis_grasses.md` — C4 photosynthesis
- `domestication_maize_teosinte.md` — C4 grass domestication comparison
- `parasitic_orebanche_striga.md` — Striga parasitism
- `25_datasets_and_catalogues/crop_species_catalogue.md`
