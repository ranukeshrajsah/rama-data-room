---
title: Relationship Records — Potato Domestication in the Andes
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: domestication_potato
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/domestication_potato.md
---

# Potato Domestication in the South American Andes

This cluster records the relationships of potato (*Solanum tuberosum* L.) domestication in the high Andes of Peru–Bolivia from wild *Solanum* species (particularly members of the *S. brevicaule* complex) roughly 7,000–10,000 years ago, including polyploidy, clonal propagation, and the crop's post-Columbian global spread. Potato is a model of tuber crop domestication.

## Taxonomic placement and wild progenitor

### R-potato-01
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Solanaceae
- **Qualifiers:** rank=species; note=cultivated_potato_is_tetraploid_(4x=48)_typically; diploid_landraces_also_exist
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Solanaceae in Solanales)
- **Confidence:** high

### R-potato-02
- **Subject:** taxon:Solanaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Solanales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-potato-03
- **Subject:** crop:Solanum_tuberosum
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild Solanum species of the S. brevicaule complex (Andean highlands)
- **Qualifiers:** domestication_center=Peru-Bolivia_Andes; timing=approx_7,000-10,000_years_ago; mechanism=selection_for_tuber_size_and_non-toxic_glycoalkaloids
- **Evidence:** comparative + archaeological
- **Source:** potato domestication literature (Spooner; Hawkes; Spooner et al. 2005)
- **Confidence:** high
- **Notes:** Exact wild progenitor debated; the S. brevicaule complex is the accepted source with later hybridizations.

### R-potato-04
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** GROWS_IN
- **Object:** habitat:Andean_high_altitude_agriculture
- **Qualifiers:** elevation=approx_3,000-4,500_m (traditional ranges); climate=cool_highlands
- **Evidence:** observational
- **Source:** potato geography literature
- **Confidence:** high

## Domestication syndrome and breeding system

### R-potato-05
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** HAS_TRAIT
- **Object:** trait:tuber_swelling_as_modified_stem (stolon)
- **Qualifiers:** note=edible_part_is_thickened_stolon_not_root_or_stem_per_se; accumulation_of_starch
- **Evidence:** comparative morphology
- **Source:** potato anatomy literature
- **Confidence:** high

### R-potato-06
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** HAS_TRAIT
- **Object:** trait:tetraploidy_and_polysomic_inheritance
- **Qualifiers:** ploidy=4x=48_chromosomes_typically; note=tetrasomic_inheritance_complicates_breeding; autopolyploid_origin_common
- **Evidence:** comparative genomic
- **Source:** potato genetics literature (Hirsch et al.)
- **Confidence:** high

### R-potato-07
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:clonal_propagation_via_tubers
- **Qualifiers:** mechanism=tubers_used_as_seed_pieces; consequence=genetically_identical_cultivars_persist_for_centuries; also_propagated_by_true_seed
- **Evidence:** observational
- **Source:** potato agronomy literature
- **Confidence:** high

### R-potato-08
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** HAS_TRAIT
- **Object:** trait:solanine_and_chaconine_glycoalkaloids
- **Qualifiers:** note=defensive_secondary_metabolites_toxic_at_high_concentrations; wild_relatives_more_toxic; breeding_selected_for_lower_content
- **Evidence:** comparative biochemical
- **Source:** potato chemistry literature; `17_plant_defense`
- **Confidence:** high

## Spread and global importance

### R-potato-09
- **Subject:** crop:Solanum_tuberosum
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_temperate_to_tropical_highlands
- **Qualifiers:** note=spread_post-1530s_via_Europe; now_4th_largest_food_crop_globally (approx)
- **Evidence:** historical + observational
- **Source:** crop history literature (Salaman; Redcliffe Salaman)
- **Confidence:** high

### R-potato-10
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; products=fresh,_processed_(chips,_fries,_starch); staple_in_European_diet
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

### R-potato-11
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** USED_FOR
- **Object:** use:industrial (starch, vodka, bioplastics)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** industrial botany literature
- **Confidence:** high

### R-potato-12
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** HAS_TRAIT
- **Object:** trait:photoperiod_sensitivity_and_daylength_response
- **Qualifiers:** note=Andean_landraces_vary_in_daylength_response; breeding_for_long-day_adaptation_enabled_European_expansion
- **Evidence:** comparative
- **Source:** potato physiology literature
- **Confidence:** high

## Disease and genetic vulnerability

### R-potato-13
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** THREATENED_BY
- **Object:** microbe:Phytophthora_infestans (late blight oomycete)
- **Qualifiers:** history=Irish_Potato_Famine_1845-52; modern_management=fungicides,_resistant_varieties
- **Evidence:** historical + observational
- **Source:** potato pathology literature
- **Confidence:** high
- **Notes:** Phytophthora infestans is an oomycete (stramenopile), not a true fungus.

### R-potato-14
- **Subject:** taxon:Solanum_tuberosum
- **Relationship:** HAS_TRAIT
- **Object:** trait:narrow_genetic_base_in_modern_cultivars
- **Qualifiers:** consequence=vulnerability_to_disease_and_pest; contrast=Andean_landraces_have_high_diversity
- **Evidence:** comparative genomic
- **Source:** potato breeding literature
- **Confidence:** high

## Conservation and wild relatives

### R-potato-15
- **Subject:** taxon:Solanum (wild Andean species)
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Andean_highlands_of_Peru_Bolivia_Argentina_Chile
- **Qualifiers:** note=rich_wild_germplasm_for_breeding; many_species_endemic_to_narrow_ranges
- **Evidence:** taxonomic-interpretation
- **Source:** Spooner et al. taxonomic literature
- **Confidence:** high

### R-potato-16
- **Subject:** taxon:Solanum_tuberosum (landraces)
- **Relationship:** USED_FOR
- **Object:** use:traditional_food (chuño — freeze-dried potato)
- **Qualifiers:** evidence_level=traditional_use; process=freeze-thaw_freeze-drying_at_high_altitude
- **Evidence:** ethnobotanical + observational
- **Source:** Andean foodways literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — tuber crops, potato breeding
- `04_plant_evolution/` — polyploidy, domestication
- `17_plant_defense/` — glycoalkaloid defenses
- `25_datasets_and_catalogues/crop_species_catalogue.md`
