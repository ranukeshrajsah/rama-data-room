---
title: Relationship Records — Rubber Domestication in the Amazon
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_rubber
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_rubber.md
---

# Rubber Domestication in the Amazon Basin

This cluster records the relationships of rubber (*Hevea brasiliensis* (Willd. ex A.Juss.) Müll.Arg., Euphorbiaceae) — the source of natural rubber — domesticated/exploited in the Amazon Basin by Indigenous peoples, its transformation into a global plantation crop in Southeast Asia after the 1876 "rubber seed theft" from Kew Gardens, and its ongoing centrality to global industry.

## Taxonomic placement

### R-rubber-01
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Euphorbiaceae
- **Qualifiers:** rank=species; note=Amazonian_tree; one_of_few_species_in_genus_Hevea_with_economic_importance
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Euphorbiaceae in Malpighiales)
- **Confidence:** high

### R-rubber-02
- **Subject:** taxon:Euphorbiaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Malpighiales
- **Qualifiers:** note=includes cassava, castor, poinsettia
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Domestication and dispersal

### R-rubber-03
- **Subject:** crop:Hevea_brasiliensis
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Amazonian Hevea populations (H. brasiliensis and related species)
- **Qualifiers:** domestication_center=Amazon_Basin; timing=centuries_of_Indigenous_use_before_commercial_exploitation; note=semi-domesticated_for_latex_tapping
- **Evidence:** comparative + historical
- **Source:** rubber history literature (Dean; Schultes)
- **Confidence:** high

### R-rubber-04
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:latex_production_in_laticifers
- **Qualifiers:** mechanism=laticifer_cells_produce_cis-1,4-polyisoprene_latex; note=latex_content_~20-30%_in_fresh_latex; tapped_by_cutting_bark
- **Evidence:** comparative biochemical
- **Source:** rubber physiology literature
- **Confidence:** high

### R-rubber-05
- **Subject:** crop:Hevea_brasiliensis
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Southeast_Asia
- **Qualifiers:** note=>90%_of_global_natural_rubber_from_Southeast_Asia_(Thailand,_Indonesia,_Malaysia,_Vietnam); introduced_via_1876_Kew_seed_transfers; Brazil_no_longer_dominant_producer
- **Evidence:** historical + observational
- **Source:** rubber crop history; FAO statistics
- **Confidence:** high
- **Notes:** The 1876 transfer of ~70,000 seeds by Henry Wickham to Kew Gardens is the famous "rubber seed theft" that shifted global production to Asia.

### R-rubber-06
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** HAS_TRAIT
- **Object:** trait:tropical_rainforest_habitat_requirement
- **Qualifiers:** climate=humid_tropical; rainfall=high; note=requires_well-distributed_rainfall_and_warm_temperatures_year-round
- **Evidence:** observational
- **Source:** rubber agronomy literature
- **Confidence:** high

## Uses and threats

### R-rubber-07
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** USED_FOR
- **Object:** use:industrial (natural rubber)
- **Qualifiers:** evidence_level=established_agronomic; note=tires,_gloves,_medical_devices,_industrial_products; synthetic_rubber_competes_but_natural_has_unique_properties
- **Evidence:** observational
- **Source:** FAO statistics; industrial literature
- **Confidence:** high

### R-rubber-08
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** DISPERSED_BY
- **Object:** fauna:agoutis_and_other_rodents (seed dispersers)
- **Qualifiers:** note=seeds_large_and_heavy; dispersed_by_terrestrial_mammals_in_Amazon; note=agoutis_cache_seeds
- **Evidence:** observational
- **Source:** Amazonian ecology literature
- **Confidence:** medium

### R-rubber-09
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** THREATENED_BY
- **Object:** process:rubber_tree_diseases
- **Qualifiers:** pathogens=South_American_leaf_blight_(Microcyclus_ulei)_in_Latin_America; note=limits_expansion_in_native_range_but_not_in_Asia
- **Evidence:** observational
- **Source:** rubber pathology literature
- **Confidence:** high

### R-rubber-10
- **Subject:** taxon:Hevea_brasiliensis
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=expected_for_euphorbiaceae; note=mycorrhizal_colonization_documented_in_Hevea_root_systems
- **Evidence:** observational
- **Source:** mycorrhiza literature; rubber agronomy
- **Confidence:** medium

## Linked corpus documents

- `domestication_cassava.md` — same family (Euphorbiaceae)
- `17_plant_defense/` — latex as defense
- `04_plant_evolution/` — crop dispersal, genetic bottlenecks
- `25_datasets_and_catalogues/crop_species_catalogue.md`
