---
title: Relationship Records — Sweet Potato Domestication in the Americas
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_sweet_potato
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_sweet_potato.md
---

# Sweet Potato Domestication in the Americas

This cluster records the relationships of sweet potato (*Ipomoea batatas* (L.) Lam., Convolvulaceae) domestication in the Americas, its hexaploid genome, the polyphyletic origin debate (Peru vs. Mesoamerica vs. Caribbean), and its remarkable pre-Columbian dispersal to Polynesia — one of the clearest cases of long-distance human-mediated plant transport before 1492.

## Taxonomic placement and genome

### R-sweetpotato-01
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** BELONGS_TO
- **Object:** taxon:Convolvulaceae
- **Qualifiers:** rank=species; note=hexaploid (6x) crop; morning glory family
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-sweetpotato-02
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** HAS_TRAIT
- **Object:** trait:hexaploidy
- **Qualifiers:** ploidy=6x; note=all_cultivated_sweet_potatoes_are_hexaploid; wild_relatives_diploid_to_tetraploid; autopolyploid_or_allopolyploid_origin_debated
- **Evidence:** comparative genomic
- **Source:** sweet potato genomics literature (Yang et al.; Muñoz-Rodríguez et al.)
- **Confidence:** high

### R-sweetpotato-03
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** HAS_TRAIT
- **Object:** trait:storage_root_and_storage_protein
- **Qualifiers:** note=tuberous_root_stores_starch_and_protein; unique storage proteins (SPVs) unrelated_to_other_crops; high_protein_content_relative_to_other_roots
- **Evidence:** comparative biochemical
- **Source:** sweet potato physiology literature
- **Confidence:** high

## Domestication and origin debate

### R-sweetpotato-04
- **Subject:** crop:Ipomoea_batatas
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Ipomoea species (likely I. trifida complex and related diploid relatives)
- **Qualifiers:** timing=approx_5,000-8,000_years_ago; origin=center_debated_(Peru-Ecuador_vs_Mesoamerica_vs_Caribbean)
- **Evidence:** comparative + phylogenomic
- **Source:** sweet potato phylogenomics (Muñoz-Rodríguez et al. 2018; Roullier et al.)
- **Confidence:** medium
- **Notes:** Polyphyletic origin is debated; multiple wild progenitors and possible secondary domestication centers.

### R-sweetpotato-05
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** HAS_TRAIT
- **Object:** trait:multiple_landraces_with_distinct_traits
- **Qualifiers:** note=five_landraces_(Okinawan,_Peruvian,_Mexican,_Caribbean,_Guatemalan); different_starch_types,_beta-carotene_content,_dry_matter
- **Evidence:** comparative
- **Source:** sweet potato landrace literature
- **Confidence:** high

## Polynesian dispersal — the key anomaly

### R-sweetpotato-06
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Polynesia (pre-Columbian)
- **Qualifiers:** note=present_in_Polynesia_(Hawaii_as_kumara,_New_Zealand,_Easter_Island)_before_1492; mechanism_human_transport_debated_(Polynesian_voyaging_vs_post-Columbian)
- **Evidence:** historical + comparative
- **Source:** Polynesian archaeology literature (Hather & Kirch; Roullier et al.)
- **Confidence:** medium
- **Notes:** Sweet potato in Polynesia is the most cited case of pre-Columbian trans-Pacific plant dispersal; exact timing and route remain debated.

### R-sweetpotato-07
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=major_global_root_crop; orange-fleshed_varieties_high_in_beta-carotene_(biofortification_target)
- **Evidence:** observational
- **Source:** FAO statistics; HarvestPlus literature
- **Confidence:** high

### R-sweetpotato-08
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** HAS_TRAIT
- **Object:** trait:clonal_propagation_via_vine_cuttings
- **Qualifiers:** mechanism=vegetative_cuttings_(not_seeds); consequence=landraces_are_clonal_lineages
- **Evidence:** observational
- **Source:** sweet potato agronomy literature
- **Confidence:** high

### R-sweetpotato-09
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** THREATENED_BY
- **Object:** process:sweet_potato_diseases
- **Qualifiers:** pathogens=viruses_(SPVD_complex),_fungi_(black_rot,_Ceratocystis),_nematodes_(Meloidogyne); impact=major_yield_constraints_in_tropics
- **Evidence:** observational
- **Source:** sweet potato pathology literature
- **Confidence:** high

### R-sweetpotato-10
- **Subject:** taxon:Ipomoea_batatas
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** association=typical_for_convolvulaceae; note=mycorrhizal_colonization_reported_in_cultivated_and_wild_forms
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

## Linked corpus documents

- `domestication_potato.md` — tuber crop comparison
- `domestication_cassava.md` — tropical root crop
- `04_plant_evolution/` — polyploidy, long-distance dispersal
- `18_plant_geography/` — Polynesian plant geography
