---
title: Relationship Records — Genetic Bottleneck in Domestication
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: genetic_bottleneck_domestication
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/genetic_bottleneck_domestication.md
---

# Genetic Bottleneck in Domestication

This cluster records the relationships of the **genetic bottleneck** — the reduction in genetic diversity that occurs when crops are domesticated from small founder populations and then propagated clonally or through narrow breeding lines. The bottleneck explains why crops have less genetic diversity than their wild relatives and why CWRs are valuable for breeding.

## The bottleneck mechanism

### R-bottleneck-01
- **Subject:** process:domestication
- **Relationship:** HAS_TRAIT
- **Object:** trait:genetic_bottleneck
- **Qualifiers:** mechanism=small_founder_population_plus_clonal_propagation_plus_intense_selection_reduces_genetic_diversity; see `crop_wild_relatives.md`
- **Evidence:** comparative + genomic
- **Source:** domestication genomics literature
- **Confidence:** high

### R-bottleneck-02
- **Subject:** process:domestication
- **Relationship:** HAS_TRAIT
- **Object:** trait:selective_sweep
- **Qualifiers:** note=genes_under_selection_during_domestication_show_reduced_diversity_around_them_(selective_sweeps); e.g._tb1_in_maize,_Waxy_in_rice
- **Evidence:** comparative genomic
- **Source:** domestication genomics literature
- **Confidence:** high

### R-bottleneck-03
- **Subject:** trait:genetic_bottleneck
- **Relationship:** HAS_TRAIT
- **Object:** trait:loss_of_genetic_diversity
- **Qualifiers:** note=domesticated_crops_have_much_less_genetic_diversity_than_wild_relatives; makes_crops_vulnerable_to_diseases_and_environmental_change
- **Evidence:** comparative genomic
- **Source:** crop genomics literature
- **Confidence:** high

## Examples

### R-bottleneck-04
- **Subject:** taxon:Zea_mays (maize)
- **Relationship:** HAS_TRAIT
- **Object:** trait:severe_genetic_bottleneck
- **Qualifiers:** note=maize_went_through_strong_bottleneck_during_domestication_from_teosinte; see `domestication_maize_teosinte.md`
- **Evidence:** comparative genomic
- **Source:** maize genomics literature
- **Confidence:** high

### R-bottleneck-05
- **Subject:** taxon:Glycine_max (soybean)
- **Relationship:** HAS_TRAIT
- **Object:** trait:genetic_bottleneck_and_clonal_propagation
- **Qualifiers:** note=soybean_domestication_involved_bottleneck; modern_cultivars_are_highly_inbred; see `domestication_soybean.md`
- **Evidence:** comparative genomic
- **Source:** soybean genomics literature
- **Confidence:** high

### R-bottleneck-06
- **Subject:** taxon:Solanum_tuberosum (potato)
- **Relationship:** HAS_TRAIT
- **Object:** trait:autotetraploid_clonal_propagation
- **Qualifiers:** note=potato_is_autotetraploid_and_propagated_clonally; severe_bottleneck_and_low_diversity_in_commercial_cultivars; see `domestication_potato.md`
- **Evidence:** comparative genomic
- **Source:** potato genomics literature
- **Confidence:** high

## Consequences and responses

### R-bottleneck-07
- **Subject:** trait:genetic_bottleneck
- **Relationship:** HAS_TRAIT
- **Object:** trait:vulnerability_to_disease_and_stress
- **Qualifiers:** note=low_genetic_diversity_makes_crops_vulnerable_to_pathogens_and_climate_change; see `13_plant_pathology/`
- **Evidence:** comparative
- **Source:** crop vulnerability literature
- **Confidence:** high

### R-bottleneck-08
- **Subject:** trait:genetic_bottleneck
- **Relationship:** THREATENED_BY
- **Object:** process:modern_breeding_narrowing
- **Qualifiers:** note=modern_breeding_further_narrows_genetic_base; monoculture_exacerbates_vulnerability; see `weed_crop_complexes.md`
- **Evidence:** observational
- **Source:** plant breeding literature
- **Confidence:** high

### R-bottleneck-09
- **Subject:** trait:genetic_bottleneck
- **Relationship:** HAS_TRAIT
- **Object:** trait:germplasm_conservation_response
- **Qualifiers:** note=germplasm_banks_and_CWR_introgression_are_responses_to_bottleneck; see `crop_wild_relatives.md`
- **Evidence:** comparative
- **Source:** germplasm conservation literature
- **Confidence:** high

## Linked corpus documents

- `crop_wild_relatives.md` — CWRs
- `domestication_maize_teosinte.md` — maize bottleneck
- `domestication_soybean.md` — soybean bottleneck
- `domestication_potato.md` — potato bottleneck
- `14_agricultural_botany/` — crop breeding
