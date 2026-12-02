---
title: Relationship Records — Barley Domestication in the Fertile Crescent
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_barley
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_barley.md
---

# Barley Domestication in the Fertile Crescent

This cluster records the relationships of barley (*Hordeum vulgare* L., Poaceae) domestication in the Fertile Crescent — one of the earliest cereals domesticated (~10,000 BP), its two-row vs. six-row inflorescence divergence, hulled vs. naked (free-threshing) forms, spread to Tibet and the Himalaya, and its enduring roles as food, malting grain, and forage.

## Taxonomic placement and wild progenitor

### R-barley-01
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** rank=species; note=major_cereal; approx_cultivars=thousands
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-barley-02
- **Subject:** crop:Hordeum_vulgare
- **Relationship:** DOMESTICATED_FROM
- **Object:** Hordeum spontaneum (wild barley)
- **Qualifiers:** domestication_center=Fertile_Crescent_(Levant); timing=approx_10,000-11,000_years_ago
- **Evidence:** comparative + archaeological
- **Source:** barley domestication literature (Zohary; Badr et al. 2000)
- **Confidence:** high

### R-barley-03
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** HAS_TRAIT
- **Object:** trait:two_row_vs_six_row_spike
- **Qualifiers:** note=two_row_spikes_have_1_grain_per_node_(more_common_in_modern_cultivars); six_row_spikes_have_3_grains_per_node; divergence_selected_early_in_domestication
- **Evidence:** comparative + archaeological
- **Source:** barley domestication literature
- **Confidence:** high

### R-barley-04
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** HAS_TRAIT
- **Object:** trait:hulled_vs_naked_free_threshing
- **Qualifiers:** hulled=glumes_tightly_enclose_grain_(requires_milling); naked=free-threshing_(easier_to_eat); note=naked_barley_domesticated_later_than_hulled
- **Evidence:** comparative + archaeological
- **Source:** barley domestication literature
- **Confidence:** high

## Spread and uses

### R-barley-05
- **Subject:** crop:Hordeum_vulgare
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_temperate_and_high_altitude_regions
- **Qualifiers:** note=spread_east_to_Tibet/Himalaya_(high-altitude_cultivation),_west_to_Europe,_north_to_Scandinavia; cold-tolerant_cereal
- **Evidence:** historical
- **Source:** crop history literature
- **Confidence:** high

### R-barley-06
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=major_food_cereal_in_some_regions; staple_in_Tibet/Himalaya_and_Northern_Africa_(barley_couscous)
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-barley-07
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** USED_FOR
- **Object:** use:malting_and_brewing
- **Qualifiers:** evidence_level=established_agronomic; note=primary_malting_grain_for_beer_and_whisky; germination_controlled_to_produce_malt
- **Evidence:** observational
- **Source:** brewing industry literature
- **Confidence:** high

### R-barley-08
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** USED_FOR
- **Object:** use:forage
- **Qualifiers:** evidence_level=established_agronomic; note=important_forage_and_feed_grain_in_temperate_regions
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-barley-09
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** HAS_TRAIT
- **Object:** trait:cold_tolerance_and_short_season
- **Qualifiers:** note=more_cold-tolerant_than_wheat; grown_in_high-latitude_and_high-altitude_environments; vernalization_requirements_in_some_varieties
- **Evidence:** comparative
- **Source:** barley physiology literature; `vernalization_epigenetics.md`
- **Confidence:** high

### R-barley-10
- **Subject:** taxon:Hordeum_vulgare
- **Relationship:** THREATENED_BY
- **Object:** process:barley_diseases
- **Qualifiers:** pathogens=fungi_(powdery_mildew,_rusts,_Fusarium_head_blight),_viruses_(barley_yellow_dwarf_virus); note=major_yield_constraints
- **Evidence:** observational
- **Source:** barley pathology literature
- **Confidence:** high

## Linked corpus documents

- `polyploidy_wheat.md` — cereal domestication comparison
- `domestication_maize_teosinte.md` — independent cereal domestication
- `vernalization_epigenetics.md` — vernalization in cereals
- `25_datasets_and_catalogues/crop_species_catalogue.md`
