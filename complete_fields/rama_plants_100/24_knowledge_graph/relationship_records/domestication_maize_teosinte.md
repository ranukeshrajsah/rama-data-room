---
title: Relationship Records — Maize Domestication from Teosinte
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_maize_teosinte
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_maize_teosinte.md
---

# Maize Domestication from Teosinte

This cluster records the relationships of maize (*Zea mays* L. subsp. *mays*) domestication from its wild relatives — primarily annual teosinte (*Zea mays* subsp. *parviglumis*) in the Balsas River valley of Mexico — including the genetic architecture of domestication, morphological transformations, and the human-mediated dispersal of maize worldwide. Maize is one of the clearest examples of domestication syndrome in a cereal crop.

## Taxonomic placement and wild progenitor

### R-maize-01
- **Subject:** taxon:Zea_mays
- **Relationship:** BELONGS_TO
- **Object:** taxon:Poaceae
- **Qualifiers:** rank=species; subspecies=mays (cultivated maize)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Poaceae in Poales)
- **Confidence:** high

### R-maize-02
- **Subject:** crop:Zea_mays
- **Relationship:** DOMESTICATED_FROM
- **Object:** taxon:Zea_mays_subsp_parviglumis (annual teosinte, Balsas River valley, Mexico)
- **Qualifiers:** domestication_center=southwestern_Mexico; timing=approx_6000-9000_years_ago (estimates vary); multiple_introgression_events
- **Evidence:** comparative + archaeological
- **Source:** teosinte literature (Doebley; Matsuoka et al. 2002; Sanchez et al.)
- **Confidence:** high
- **Notes:** Subsp. parviglumis is the primary progenitor; subsp. mexicana contributed later introgressions.

### R-maize-03
- **Subject:** taxon:Zea_mays_subsp_parviglumis
- **Relationship:** GROWS_IN
- **Object:** habitat:seasonal_tropical_dry_forest (Balsas River valley)
- **Qualifiers:** status=wild_ancestor; note=teosinte still occurs sympatrically with maize in Mexico
- **Evidence:** observational
- **Source:** teosinte ecology literature; corpus `18_plant_geography`
- **Confidence:** high

### R-maize-04
- **Subject:** taxon:Zea_mays_subsp_parviglumis
- **Relationship:** HAS_TRAIT
- **Object:** trait:tiny_hard_corn_with_hard_testa
- **Qualifiers:** morphology=tiny_caryopsis_with_hard_glume_enclosure,_easily_shatters; contrast=cultivated_maize_has_soft_naked_kernel_on_rachis
- **Evidence:** comparative
- **Source:** maize domestication literature
- **Confidence:** high

## Domestication syndrome traits

### R-maize-05
- **Subject:** taxon:Zea_mays (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:non-shattering_rachis (tough rachis, reduced seed dispersal)
- **Qualifiers:** mechanism=selection_against_shattering; genes_include_tbx1_domestication_locus (approx)
- **Evidence:** comparative + direct-experimental (QTL mapping)
- **Source:** Doebley & Stec 1991; Boffa et al. 2015
- **Confidence:** high

### R-maize-06
- **Subject:** taxon:Zea_mays (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:soft_starchy_kernel (floury/soft endosperm)
- **Qualifiers:** contrast=teosinte_hard_starchy_kernel; consequence=more_digestible_and_cookable_food
- **Evidence:** comparative
- **Source:** maize domestication literature
- **Confidence:** high

### R-maize-07
- **Subject:** taxon:Zea_mays (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:enlarged_apical_ear (ear replaced by apical tassel position)
- **Qualifiers:** morphological_shift=female_inflorescence_ear_develops_laterally,_tassel_reduced; architecturally_distinct_from_teosinte
- **Evidence:** comparative
- **Source:** maize morphology literature
- **Confidence:** high

### R-maize-08
- **Subject:** taxon:Zea_mays (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:reduced_ear_number_and_branching
- **Qualifiers:** teosinte=highly_branched_multiple_small_ears; cultivated=one_or_few_ears,_larger_size
- **Evidence:** comparative
- **Source:** maize domestication literature
- **Confidence:** high

## Human uses and global spread

### R-maize-09
- **Subject:** taxon:Zea_mays
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; products=grain_(tortilla,_pozole,_cornmeal); staple_for_millions
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-maize-10
- **Subject:** taxon:Zea_mays
- **Relationship:** USED_FOR
- **Object:** use:feed_and_industrial
- **Qualifiers:** products=animal_feed,_ethanol,_starch,_sweeteners,_bioplastics; evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-maize-11
- **Subject:** crop:Zea_mays
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropical_subtropical_temperate_belts
- **Qualifiers:** note=introduced_to_eurasia_africa_europe_post-columbian_exchange; now_3rd_largest_grain_cereal_globally (approx)
- **Evidence:** historical + observational
- **Source:** crop history literature
- **Confidence:** high

## Genetic and evolutionary notes

### R-maize-12
- **Subject:** taxon:Zea_mays
- **Relationship:** HAS_TRAIT
- **Object:** trait:high_genetic_diversity_and_admixture
- **Qualifiers:** mechanism=repeated_introgression_from_teosinte_and_other_Zea; note=landraces_retain_teosinte_admixture
- **Evidence:** comparative genomic
- **Source:** teosinte genomics literature (Hufford et al.; Matsuoka et al.)
- **Confidence:** high

### R-maize-13
- **Subject:** taxon:Zea_mays
- **Relationship:** HAS_TRAIT
- **Object:** trait:C4_photosynthesis
- **Qualifiers:** note=maize_is_C4_grass_of_andropogoneae_tribe_(approx); consequence=high_photosynthetic_efficiency_in_hot_climates
- **Evidence:** comparative
- **Source:** `c4_photosynthesis_grasses.md` R-c4-08
- **Confidence:** high

### R-maize-14
- **Subject:** taxon:Zea_mays
- **Relationship:** HAS_TRAIT
- **Object:** trait:monoecious_sexual_system
- **Qualifiers:** structure=separate_male_tassel_and_female_ear; facilitates_hybrid_seed_production
- **Evidence:** observational
- **Source:** maize morphology literature
- **Confidence:** high

## Conservation and wild relatives

### R-maize-15
- **Subject:** taxon:Zea_mays_subsp_parviglumis
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_maize-teosinte_gene_flow
- **Qualifiers:** drivers=conversion_of_dry_forest,_sympatric_maize_introduction,_genetic_swamping
- **Evidence:** observational
- **Source:** teosinte conservation literature
- **Confidence:** medium

### R-maize-16
- **Subject:** taxon:Zea (genus)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Mexico_and_Central_America
- **Qualifiers:** note=genus_diversity_centered_in_Mesoamerica; includes_teosinte_and_maize_landraces
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; maize literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — cereal crops, domestication
- `04_plant_evolution/` — domestication syndrome
- `25_datasets_and_catalogues/crop_species_catalogue.md`
- `c4_photosynthesis_grasses.md` — maize as C4 model
