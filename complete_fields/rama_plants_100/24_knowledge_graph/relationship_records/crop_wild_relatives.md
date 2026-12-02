---
title: Relationship Records — Crop Wild Relatives
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: crop_wild_relatives
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/crop_wild_relatives.md
---

# Crop Wild Relatives — The Wild Side of Domestication

This cluster records the relationships of **crop wild relatives (CWRs)** — wild plant species closely related to crops that can hybridize with them and serve as reservoirs of genetic diversity for breeding. CWRs are critical for crop improvement (disease resistance, stress tolerance) and their conservation is a global priority.

## The crop–wild continuum

### R-cwr-01
- **Subject:** trait:crop_wild_relatives
- **Relationship:** HAS_TRAIT
- **Object:** trait:wild_counterpart_of_crop
- **Qualifiers:** note=CWRs_are_wild_species_able_to_hybridize_with_crops; they_retain_genetic_diversity_lost_in_domesticated_germplasm; see `weed_crop_complexes.md` for_weed_complexes
- **Evidence:** comparative
- **Source:** CWR literature (Harlan & de Wet; Maxted et al.)
- **Confidence:** high

### R-cwr-02
- **Subject:** trait:crop_wild_relatives
- **Relationship:** HAS_TRAIT
- **Object:** trait:genetic_diversity_reservoir
- **Qualifiers:** note=domestication_reduces_genetic_diversity_in_crops; CWRs_retain_alleles_for_disease_resistance,_stress_tolerance,_and_other_traits; see `genetic_bottleneck_domestication.md`
- **Evidence:** comparative
- **Source:** CWR conservation literature
- **Confidence:** high

## Examples of important CWRs

### R-cwr-03
- **Subject:** taxon:Zea_mays (maize)
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:Zea_parviglume (teosinte)
- **Qualifiers:** note=teosinte_is_the_wild_progenitor; see `domestication_maize_teosinte.md`; still_hybridizes_with_maize
- **Evidence:** comparative
- **Source:** maize domestication literature
- **Confidence:** high

### R-cwr-04
- **Subject:** taxon:Solanum (potato, tomato, eggplant)
- **Relationship:** HAS_TRAIT
- **Object:** trait:rich_CWR_diversity
- **Qualifiers:** note=Solanum_has_many_CWRs_in_the_Andes_and_Mexico; sources_of_disease_resistance_genes; see `domestication_potato.md`
- **Evidence:** comparative
- **Source:** Solanum CWR literature
- **Confidence:** high

### R-cwr-05
- **Subject:** taxon:Glycine (soybean)
- **Relationship:** HAS_TRAIT
- **Object:** trait:wild_soybean_relatives
- **Qualifiers:** note=Glycine_soja_(wild_soybean)_is_the_progenitor; other_wild_Glycine_species_are_CWRs; see `domestication_soybean.md`
- **Evidence:** comparative
- **Source:** soybean domestication literature
- **Confidence:** high

### R-cwr-06
- **Subject:** taxon:rice (Oryza sativa)
- **Relationship:** HAS_TRAIT
- **Object:** trait:wild_Oryza_relatives
- **Qualifiers:** note=20+_wild_Oryza_species_are_CWRs; sources_of_stress_tolerance_and_disease_resistance_genes
- **Evidence:** comparative
- **Source:** rice CWR literature
- **Confidence:** high

## Conservation and use

### R-cwr-07
- **Subject:** trait:crop_wild_relatives
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_genetic_erosion
- **Qualifiers:** threats=habitat_conversion,_climate_change,_genetic_dilution_from_gene_flow_with_crops; see `17_conservation/`
- **Evidence:** observational
- **Source:** CWR conservation literature
- **Confidence:** high

### R-cwr-08
- **Subject:** trait:crop_wild_relatives
- **Relationship:** USED_FOR
- **Object:** use:breeding_and_crop_improvement
- **Qualifiers:** evidence_level=established_agronomic; note=CWRs_are_used_in_breeding_programs_to_introgress_desirable_traits_into_crops
- **Evidence:** observational
- **Source:** plant breeding literature
- **Confidence:** high

### R-cwr-09
- **Subject:** trait:crop_wild_relatives
- **Relationship:** HAS_TRAIT
- **Object:** trait:gene_flow_with_crops
- **Qualifiers:** note=CWRs_can_hybridize_with_crops_but_gene_flow_is_often_limited_by_ploidy,_flowering_time,_and_geography; see `weed_crop_complexes.md`
- **Evidence:** comparative
- **Source:** crop-wild gene flow literature
- **Confidence:** high

## Linked corpus documents

- `weed_crop_complexes.md` — crop-weed complexes
- `genetic_bottleneck_domestication.md` — genetic bottleneck
- `domestication_maize_teosinte.md` — teosinte example
- `domestication_potato.md` — Solanum CWRs
- `17_conservation/` — CWR conservation
