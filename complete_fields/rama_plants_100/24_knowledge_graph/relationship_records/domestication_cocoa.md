---
title: Relationship Records — Cocoa Domestication in the Neotropics
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_cocoa
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_cocoa.md
---

# Cocoa Domestication in the Neotropics

This cluster records the relationships of cocoa (*Theobroma cacao* L., family Malvaceae s.l.) domestication in Mesoamerica (Mexico/Central America) and possibly the Amazonian foothills of South America, including its cauliflorous flowering, bat pollination, clonal propagation, and transformation into the global chocolate industry.

## Taxonomic placement and wild progenitor

### R-cocoa-01
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** BELONGS_TO
- **Object:** taxon:Malvaceae
- **Qualifiers:** rank=species; note=obligate_crop; family_circumscription_includes_former_Theobromataceae_and_Sterculiaceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Malvaceae in Malvales)
- **Confidence:** high

### R-cocoa-02
- **Subject:** taxon:Malvaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Malvales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-cocoa-03
- **Subject:** crop:Theobroma_cacao
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Theobroma cacao populations of Mesoamerica and Amazonian foothills
- **Qualifiers:** domestication_centers=Mesoamerica_and_upper_Amazon_(two_centers_debated); timing=approx_3,000-5,000_years_ago; mechanism=selection_for_pod_size,_seed_number,_flavor
- **Evidence:** comparative + archaeological
- **Source:** cocoa domestication literature (Motamayor et al. 2008; Phillips et al.)
- **Confidence:** medium
- **Notes:** Domestication centers and progenitor populations remain debated; evidence supports at least two centers.

### R-cocoa-04
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_lowland_rainforest_understory
- **Qualifiers:** climate=tropical_lowland; note=grows_under_shade_in_traditional_agroforestry_systems
- **Evidence:** observational
- **Source:** cocoa ecology literature
- **Confidence:** high

## Domestication syndrome and floral biology

### R-cocoa-05
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** HAS_TRAIT
- **Object:** trait:cauliflorous_and_ramiflorous_flowering
- **Qualifiers:** structure=flowers_emerge_directly_from_trunk_and_large_branches; consequence=bat_pollination_adaptation; unusual_among_crop_trees
- **Evidence:** observational
- **Source:** cocoa morphology literature
- **Confidence:** high

### R-cocoa-06
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** POLLINATED_BY
- **Object:** fauna:bats (primary) and midges (secondary)
- **Qualifiers:** mechanism=small_pinkish_flowers_produce_faint_musky_scent_at_night; bats_transfer_pollen_between_cauliflorous_flowers; midges_contribute_in_some_regions
- **Evidence:** observational + direct-experimental
- **Source:** cocoa pollination literature; `coevolution_pollinator_syndrome.md` R-coev-06
- **Confidence:** high
- **Notes:** Bat pollination is the classic chiropterophily example in crops; midge pollination is secondary but important in some West African plantings.

### R-cocoa-07
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:clonal_propagation_via_grafting_and_cuttings
- **Qualifiers:** mechanism=grafting_of_selected_clones; consequence=highly_heterozygous_species_propagated_clonally_to_fix_traits
- **Evidence:** observational
- **Source:** cocoa agronomy literature
- **Confidence:** high

### R-cocoa-08
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** HAS_TRAIT
- **Object:** trait:highly_heterozygous_genome
- **Qualifiers:** note=extreme_heterozygosity_complicates_breeding; self-incompatibility_common
- **Evidence:** comparative genomic
- **Source:** cocoa genomics literature (Argout et al.)
- **Confidence:** high

## Uses and global spread

### R-cocoa-09
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** USED_FOR
- **Object:** use:food (chocolate, cocoa)
- **Qualifiers:** evidence_level=established_agronomic; products=cocoa_beans,_chocolate,_cocoa_powder,_cocoa_butter; major_crops_Ivory_Coast,_Ghana,_Indonesia,_Ecuador,_Nigeria,_Cameroon
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-cocoa-10
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** PRODUCES
- **Object:** product:cocoa_beans (seeds of pod)
- **Qualifiers:** note=seeds_fermented_and_dried_before_processing; fermentation_develops_flavor_precursors
- **Evidence:** observational
- **Source:** cocoa processing literature
- **Confidence:** high

### R-cocoa-11
- **Subject:** crop:Theobroma_cacao
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:tropical_lowland_belts (West Africa, Southeast Asia, Latin America)
- **Qualifiers:** note=major_producers_West_Africa_dominates_~60%+; spread_via_colonial_trade
- **Evidence:** observational
- **Source:** cocoa statistics
- **Confidence:** high

## Chemistry and processing

### R-cocoa-12
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** HAS_TRAIT
- **Object:** trait:cocoa_butter_and_flavanol_chemistry
- **Qualifiers:** note=cocoa_butter_(theobromine,_caffeine,_flavanols); health_claims_mixed_evidence
- **Evidence:** comparative biochemical
- **Source:** cocoa chemistry literature
- **Confidence:** high

### R-cocoa-13
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine
- **Qualifiers:** evidence_level=traditional_use; note=traditional_uses_in_Mesoamerican_cultures; clinical_evidence_for_health_claims_limited
- **Evidence:** ethnobotanical
- **Source:** `16_ethnobotany/` medicinal plants
- **Confidence:** medium
- **Notes:** Do not conflate traditional use with clinical evidence.

## Threats and conservation

### R-cocoa-14
- **Subject:** taxon:Theobroma_cacao
- **Relationship:** THREATENED_BY
- **Object:** process:witches'_broom_disease_and_cocoa_swollen_shoot_virus
- **Qualifiers:** pathogens=Moniliophthora_perniciosa_and_Cocoa_swollen_shoot_virus; impact=major_losses_in_Brazil_and_West_Africa
- **Evidence:** observational
- **Source:** cocoa pathology literature
- **Confidence:** high

### R-cocoa-15
- **Subject:** taxon:Theobroma (wild relatives)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Neotropics (Mexico to Amazonia)
- **Qualifiers:** note=~20+_wild_Theobroma_species; wild_relatives_important_for_breeding_disease_resistance
- **Evidence:** taxonomic-interpretation
- **Source:** cocoa taxonomy literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — tropical tree crops
- `04_plant_evolution/` — heterozygosity, clonal crops
- `coevolution_pollinator_syndrome.md` — bat pollination syndrome
- `17_plant_defense/` — disease resistance
- `25_datasets_and_catalogues/crop_species_catalogue.md`
