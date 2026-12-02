---
title: Relationship Records — Citrus Domestication in Asia
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_citrus
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_citrus.md
---

# Citrus Domestication in Southeast Asia

This cluster records the relationships of citrus (*Citrus* spp., Rutaceae) — a genus defined by complex hybridization rather than clean species boundaries — domesticated in Southeast Asia and spread worldwide via the Silk Road and colonial routes. The genus includes oranges, mandarins, lemons, limes, grapefruit, and citrons, all descended from a handful of wild progenitor species.

## Taxonomic placement — the hybrid genus problem

### R-citrus-01
- **Subject:** taxon:Citrus
- **Relationship:** BELONGS_TO
- **Object:** taxon:Rutaceae
- **Qualifiers:** rank=genus; note=approx_10-20_species_but_most_cultivated_citrus_are_hybrids; taxonomy_debated
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Rutaceae in Sapindales)
- **Confidence:** medium
- **Notes:** Citrus taxonomy is genuinely difficult; cultivated "species" like orange and lemon are hybrids, and wild progenitor boundaries are debated.

### R-citrus-02
- **Subject:** taxon:Rutaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Sapindales
- **Qualifiers:** note=includes maples, cashews, mahogany
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-citrus-03
- **Subject:** taxon:Citrus_sinensis (sweet orange)
- **Relationship:** HAS_TRAIT
- **Object:** trait:hybrid_origin
- **Qualifiers:** parents=Citrus_maxima_(pomelo)×Citrus_reticulata_(mandarin); note=most_commercial_oranges_are_this_single_hybrid_clone
- **Evidence:** comparative genomic
- **Source:** citrus phylogenomics literature
- **Confidence:** high

### R-citrus-04
- **Subject:** taxon:Citrus_limon (lemon)
- **Relationship:** HAS_TRAIT
- **Object:** trait:hybrid_origin
- **Qualifiers:** parents_likely=Citrus_medica_(citron)×Citrus_aurantifolia_(lime)or_related; note=lemon_origin_debated
- **Evidence:** comparative genomic
- **Source:** citrus phylogenomics literature
- **Confidence:** medium

## Domestication and spread

### R-citrus-05
- **Subject:** crop:Citrus_complex
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Citrus species of SE Asia (pomelo, mandarin, citron, lime, and relatives)
- **Qualifiers:** domestication_center=SE_Asia_(China_to_India); timing=approx_4,000-7,000_years_ago; note=multiple_species_and_hybrids_selected
- **Evidence:** comparative + historical
- **Source:** citrus domestication literature
- **Confidence:** high

### R-citrus-06
- **Subject:** crop:Citrus_complex
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_subtropics_and_tropics
- **Qualifiers:** note=spread_via_Silk_Road_to_Middle_East_and_Mediterranean,_then_to_Americas; major_producers_Brazil,_China,_India,_US_(Florida,_California),_Spain,_Mexico
- **Evidence:** historical + observational
- **Source:** crop history literature; FAO statistics
- **Confidence:** high

### R-citrus-07
- **Subject:** taxon:Citrus_complex
- **Relationship:** HAS_TRAIT
- **Object:** trait:evergreen_tropical_subtropical_tree
- **Qualifiers:** note=evergreen_tree; frost-sensitive; requires_subtropical_tropical_climate; grown_in_orchards_worldwide
- **Evidence:** observational
- **Source:** citrus agronomy literature
- **Confidence:** high

## Uses and threats

### R-citrus-08
- **Subject:** taxon:Citrus_complex
- **Relationship:** USED_FOR
- **Object:** use:food (fresh fruit, juice)
- **Qualifiers:** evidence_level=established_agronomic; note=major_global_fruit_crop; orange_juice_and_fresh_fruit_dominant; vitamin_C_rich
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-citrus-09
- **Subject:** taxon:Citrus_complex
- **Relationship:** USED_FOR
- **Object:** use:industrial (essential oils, flavorings)
- **Qualifiers:** evidence_level=established_agronomic; note=peel_oils_for_flavoring_and_fragrance; byproducts_for_animal_feed_and_biogas
- **Evidence:** observational
- **Source:** citrus industry literature
- **Confidence:** high

### R-citrus-10
- **Subject:** taxon:Citrus_complex
- **Relationship:** THREATENED_BY
- **Object:** process:citrus_diseases
- **Qualifiers:** pathogens=Citrus_greening_(HLB,_Candidatus_Liberibacter_asianus),_citrus_canker_(Xanthomonas),_Tristeza_virus; note=HLB_is_devastating_and_has_no_cure
- **Evidence:** observational
- **Source:** citrus pathology literature
- **Confidence:** high

## Linked corpus documents

- `domestication_tea.md` — another Asian crop
- `18_plant_geography/` — crop geography
- `25_datasets_and_catalogues/crop_species_catalogue.md`
- `04_plant_evolution/` — hybrid speciation
