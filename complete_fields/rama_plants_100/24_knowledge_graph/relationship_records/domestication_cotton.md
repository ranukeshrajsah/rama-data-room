---
title: Relationship Records — Cotton Domestication in Multiple Centers
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_cotton
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_cotton.md
---

# Cotton Domestication in Multiple Independent Centers

This cluster records the relationships of cotton domestication — a striking example of *multiple independent domestication events* — from wild *Gossypium* species in at least three regions: Old World (Africa/Asia: *G. arboreum*, *G. herbaceum*), Mesoamerica (*G. hirsutum*), and South America (*G. barbadense*). The crop provides the world's dominant natural fiber.

## Taxonomic placement

### R-cotton-01
- **Subject:** taxon:Gossypium
- **Relationship:** BELONGS_TO
- **Object:** taxon:Malvaceae
- **Qualifiers:** rank=genus; note=~45_species_including_4_domesticated_diploids_and_1_allotetraploid
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Malvaceae in Malvales)
- **Confidence:** high

### R-cotton-02
- **Subject:** taxon:Malvaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Malvales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Independent domestication events

### R-cotton-03
- **Subject:** taxon:Gossypium arboreum (tree cotton)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Gossypium species of Africa/Asia
- **Qualifiers:** domestication_center=South_Asia_(India/Pakistan)_and_Africa; timing=approx_5,000-7,000_years_ago; ploidy=diploid_A_genome_(2n=26)
- **Evidence:** comparative + archaeological
- **Source:** cotton domestication literature (Wendel et al.)
- **Confidence:** medium
- **Notes:** Old World cottons (G. arboreum and G. herbaceum) were domesticated independently in Africa and Asia.

### R-cotton-04
- **Subject:** taxon:Gossypium herbaceum (Levant cotton)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Gossypium species of Africa
- **Qualifiers:** domestication_center=Northeast_Africa/Arabian_Peninsula; timing=approx_5,000-7,000_years_ago; ploidy=diploid_B_genome_(2n=26)
- **Evidence:** comparative + archaeological
- **Source:** cotton domestication literature (Wendel et al.)
- **Confidence:** medium

### R-cotton-05
- **Subject:** taxon:Gossypium hirsutum (upland cotton)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Gossypium hirsutum populations of Mesoamerica
- **Qualifiers:** domestication_center=Mesoamerica_(Mexico/Central_America); timing=approx_5,000-8,000_years_ago; ploidy=allotetraploid_AD_genome_(2n=52)
- **Evidence:** comparative + archaeological
- **Source:** Wendel et al. cotton literature
- **Confidence:** high
- **Notes:** G. hirsutum is an allotetraploid formed by hybridization between A-genome and D-genome ancestors.

### R-cotton-06
- **Subject:** taxon:Gossypium barbadense (Egyptian/Sea Island cotton)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Gossypium barbadense populations of northwestern South America
- **Qualifiers:** domestication_center=Peru/Ecuador; timing=approx_5,000-8,000_years_ago; ploidy=allotetraploid_AD_genome_(2n=52)
- **Evidence:** comparative + archaeological
- **Source:** Wendel et al. cotton literature
- **Confidence:** medium

## Domestication syndrome and fiber traits

### R-cotton-07
- **Subject:** taxon:Gossypium (cultivated species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:elongated_seed_hairs (lint)
- **Qualifiers:** note=seed_trichomes_are_the_harvested_fiber; domestication_selected_for_longer_finer_lint
- **Evidence:** comparative
- **Source:** cotton morphology literature
- **Confidence:** high

### R-cotton-08
- **Subject:** taxon:Gossypium hirsutum
- **Relationship:** HAS_TRAIT
- **Object:** trait:allotetraploidy_via_allopolyploidization
- **Qualifiers:** mechanism=hybridization_A-genome_(Old_World)_×_D-genome_(New_World)~1-2_mya; consequence=heterosis_and_gene_subfunctionalization
- **Evidence:** comparative genomic
- **Source:** cotton genomics literature (Wendel et al. 2012)
- **Confidence:** high

### R-cotton-09
- **Subject:** taxon:Gossypium hirsutum
- **Relationship:** HAS_TRAIT
- **Object:** trait:fiber_quality_traits
- **Qualifiers:** measures=fiber_length,_strength,_fineness,_maturity; modern_breeding_targets_longer_stronger_fiber
- **Evidence:** comparative
- **Source:** cotton breeding literature
- **Confidence:** high

### R-cotton-10
- **Subject:** taxon:Gossypium (cultivated)
- **Relationship:** HAS_TRAIT
- **Object:** trait:gossypol_defense
- **Qualifiers:** note=gossypol_is_a_toxic_terpenoid_defense_against_herbivores; seeds_highly_toxic_to_non-ruminants; modern_low-gossypol_mutants_bred
- **Evidence:** comparative biochemical
- **Source:** `17_plant_defense`; cotton chemistry literature
- **Confidence:** high

## Uses and global spread

### R-cotton-11
- **Subject:** taxon:Gossypium hirsutum
- **Relationship:** USED_FOR
- **Object:** use:fiber (textile, clothing)
- **Qualifiers:** evidence_level=established_agronomic; note=dominant_natural_fiber_crop; >90%_of_world_cotton_is_G._hirsutum (approx)
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-cotton-12
- **Subject:** taxon:Gossypium (multiple species)
- **Relationship:** USED_FOR
- **Object:** use:oilseed_and_forage
- **Qualifiers:** evidence_level=established_agronomic; products=cottonseed_oil,_cottonseed_meal_(animal_feed)
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-cotton-13
- **Subject:** crop:Gossypium hirsutum
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropical_subtropical_belts
- **Qualifiers:** note=major_producers_China,_India,_US,_Brazil,_Pakistan,_Uzbekistan
- **Evidence:** observational
- **Source:** crop statistics
- **Confidence:** high

## Disease and breeding

### R-cotton-14
- **Subject:** taxon:Gossypium hirsutum
- **Relationship:** THREATENED_BY
- **Object:** process:pest_and_pathogen_pressure
- **Qualifiers:** examples=boll_weevil,_bollworm,_verticillium_wilt,_fusarium_wilt; management=Bt_transgenic_cotton,_IPM
- **Evidence:** observational
- **Source:** cotton pathology literature
- **Confidence:** high

### R-cotton-15
- **Subject:** taxon:Gossypium (wild species)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Old_World_(Africa/Asia) and New_World_(Americas)
- **Qualifiers:** note=wild_relatives_critical_for_breeding_resistance_traits
- **Evidence:** taxonomic-interpretation
- **Source:** cotton germplasm literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — fiber crops
- `04_plant_evolution/` — allopolyploidy, multiple domestication
- `17_plant_defense/` — gossypol defenses
- `25_datasets_and_catalogues/crop_species_catalogue.md`
