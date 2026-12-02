---
title: "Relationship Records — Parasitic Plants: Hydnora, Balanophora, Langsdorffia"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_hydnora_balanophora_langsdorffia.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_hydnora_balanophora_langsdorffia
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Parasitic Plants: Hydnora, Balanophora, and Langsdorffia

This cluster records the relationships of three holoparasitic plant genera with extreme adaptations: **Hydnora** (*Hydnora* spp., family Hydnoraceae) — African root parasites with huge carrion flowers; **Balanophora** (*Balanophora* spp., family Balanophoraceae) — root parasites of tropical forests; and **Langsdorffia** (*Langsdorffia* spp., Balanophoraceae) — South American root parasites. These represent convergent evolution of holoparasitism across different families.

## Taxonomic placement

### R-hyd-01
- **Subject:** taxon:Hydnora
- **Relationship:** BELONGS_TO
- **Object:** taxon:Hydnoraceae
- **Qualifiers:** rank=genus; note=~10-16_species_estimates_vary; holoparasites; sub-Saharan_Africa
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Hydnoraceae taxonomy
- **Confidence:** high

### R-hyd-02
- **Subject:** taxon:Balanophora
- **Relationship:** BELONGS_TO
- **Object:** taxon:Balanophoraceae
- **Qualifiers:** rank=genus; note=~15_species_estimates_vary; holoparasites; tropical_and_subtropical_regions
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Balanophoraceae taxonomy
- **Confidence:** high

### R-hyd-03
- **Subject:** taxon:Langsdorffia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Balanophoraceae
- **Qualifiers:** rank=genus; note=~3-4_species; holoparasites; South_America
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Balanophoraceae taxonomy
- **Confidence:** high

### R-hyd-04
- **Subject:** taxon:Hydnoraceae
- **Relationship:** BELONGS_TO
- **Object:** order:Caryophyllales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-hyd-05
- **Subject:** taxon:Balanophoraceae
- **Relationship:** BELONGS_TO
- **Object:** order:Santalales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

## Holoparasitism and haustoria

### R-hyd-06
- **Subject:** taxon:Hydnora, Balanophora, Langsdorffia
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:holoparasitism_via_root_haustoria
- **Qualifiers:** mechanism=seedlings_or_tubers_penetrate_host_roots; haustoria_connect_to_host_vascular_tissue; parasite_obtains_water,_minerals,_and_carbohydrates; no_photosynthesis
- **Evidence:** direct-experimental
- **Source:** parasitic plant physiology literature
- **Confidence:** high

### R-hyd-07
- **Subject:** taxon:Hydnora, Balanophora, Langsdorffia
- **Relationship:** HAS_TRAIT
- **Object:** trait:reduced_non-photosynthetic_body
- **Qualifiers:** note=holoparasites_have_no_leaves_or_chlorophyll; some_have_underground_tubers_or_rhizomes; depend_entirely_on_host
- **Evidence:** observational
- **Source:** parasitic plant morphology literature
- **Confidence:** high

## Hydnora — African root parasite with carrion flowers

### R-hyd-08
- **Subject:** taxon:Hydnora africana and relatives
- **Relationship:** HAS_TRAIT
- **Object:** trait:large_carrion-scented_flowers_emerging_from_ground
- **Qualifiers:** structure=flowers_emerge_directly_from_soil_like_large_fleshy_tongues; odor_of_decaying_meat_attracts_beetles_and_flies; unique_among_parasitic_plants
- **Evidence:** direct-experimental
- **Source:** Hydnora morphology literature
- **Confidence:** high

### R-hyd-09
- **Subject:** taxon:Hydnora spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:carrion_beetles_and_flies
- **Qualifiers:** mechanism=fetid_odor_attracts_dung_beetles_and_flies; insects_enter_flower_chamber_and_transfer_pollen; specialized_pollination
- **Evidence:** observational
- **Source:** Hydnora pollination literature
- **Confidence:** high

### R-hyd-10
- **Subject:** taxon:Hydnora spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:sub-Saharan_African_dry_forests_and_savannas
- **Qualifiers:** range=sub-Saharan_Africa; habitat=dry_forests,_savannas,_and_semi-arid_areas; parasitic_on_euphorbs_and_other_plants
- **Evidence:** observational
- **Source:** Hydnora ecology literature
- **Confidence:** high

### R-hyd-11
- **Subject:** taxon:Hydnora spp.
- **Relationship:** PARASITIZES
- **Object:** taxon:Euphorbia and other plants
- **Qualifiers:** host_range=varies_by_species; some_species_parasitize_Euphorbia; others_have_broader_host_ranges
- **Evidence:** observational
- **Source:** Hydnora host literature
- **Confidence:** medium

## Balanophora — tropical root parasite

### R-hyd-12
- **Subject:** taxon:Balanophora spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:underground_tuberous_body_with_reduced_flowers
- **Qualifiers:** structure=plant_body_is_underground_tuber_or_rhizome; small_reduced_flowers_emerge_in_clusters; orange_or_red_coloration
- **Evidence:** observational
- **Source:** Balanophora morphology literature
- **Confidence:** high

### R-hyd-13
- **Subject:** taxon:Balanophora spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:small_insects_(flies,_beetles)
- **Qualifiers:** mechanism=small_reduced_flowers_attract_small_insects; pollination_mechanism_not_well_understood
- **Evidence:** observational
- **Source:** Balanophora pollination literature
- **Confidence:** low
- **Notes:** Pollination biology of Balanophora is poorly documented — research gap.

### R-hyd-14
- **Subject:** taxon:Balanophora spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_forests
- **Qualifiers:** range=tropical_and_subtropical_regions_worldwide; habitat=forest_understory_and_floor; often_parasitic_on_trees_and_shrubs
- **Evidence:** observational
- **Source:** Balanophora ecology literature
- **Confidence:** high

### R-hyd-15
- **Subject:** taxon:Balanophora spp.
- **Relationship:** PARASITIZES
- **Object:** taxon:diverse_trees_and_shrubs
- **Qualifiers:** host_range=broad_among_woody_plants; some_species_show_host_preferences
- **Evidence:** observational
- **Source:** Balanophora host literature
- **Confidence:** medium

## Langsdorffia — South American root parasite

### R-hyd-16
- **Subject:** taxon:Langsdorffia spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:underground_body_with_stout_flower_scapes
- **Qualifiers:** structure=plant_body_is_underground; stout_flower_scapes_emerge_with_dense_heads_of_small_flowers; similar_to_Balanophora
- **Evidence:** observational
- **Source:** Langsdorffia morphology literature
- **Confidence:** high

### R-hyd-17
- **Subject:** taxon:Langsdorffia spp.
- **Relationship:** GROWS_IN
- **Object:** habitat:South_American_cloud_forests_and_montane_forests
- **Qualifiers:** range=South_America_(especially_Andes_and_southern_Brazil); habitat=montane_forests,_cloud_forests
- **Evidence:** observational
- **Source:** Langsdorffia ecology literature
- **Confidence:** high

### R-hyd-18
- **Subject:** taxon:Langsdorffia spp.
- **Relationship:** PARASITIZES
- **Object:** taxon:trees_and_shrubs_in_montane_forests
- **Qualifiers:** host_range=varies; often_parasitic_on_Ericaceae_and_other_montane_forest_plants
- **Evidence:** observational
- **Source:** Langsdorffia host literature
- **Confidence:** medium

## Comparative holoparasitism

### R-hyd-19
- **Subject:** taxon:Hydnora, Balanophora, Langsdorffia
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_evolution_of_holoparasitism
- **Qualifiers:** note=holoparasitism_evolved_independently_in_Hydnoraceae_(Caryophyllales)_and_Balanophoraceae_(Santalales); different_families_but_similar_adaptations
- **Evidence:** comparative phylogenetic
- **Source:** parasitic plant evolution literature
- **Confidence:** high

### R-hyd-20
- **Subject:** taxon:Balanophoraceae
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:mycorrhizal_fungi
- **Qualifiers:** note=some_evidence_suggests_Balanophoraceae_may_have_my corrhizal_associations; parasitic_plants_can_retain_or_re-evolve_my corrhizal_relationships
- **Evidence:** observational
- **Source:** parasitic plant mycorrhiza literature
- **Confidence:** low
- **Notes:** Mycorrhizal status of these parasites is poorly understood — research gap.

## Conservation

### R-hyd-21
- **Subject:** taxon:Hydnora spp.
- **Relationship:** THREATENED_BY
- **Object:** process:habitat_loss_and_overcollection
- **Qualifiers:** drivers=deforestation,_land_use_change,_collection_for_traditional_medicine
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

### R-hyd-22
- **Subject:** taxon:Balanophora and Langsdorffia
- **Relationship:** THREATENED_BY
- **Object:** process:deforestation_and_habitat_loss
- **Qualifiers:** drivers=tropical_and_montane_deforestation,_climate_change,_tourism_disturbance
- **Evidence:** observational
- **Source:** conservation literature
- **Confidence:** medium

## Linked corpus documents

- `parasitic_rafflesia_sapria.md` — other holoparasites
- `parasitic_orebanche_striga.md` — root parasites
- `mistletoe_parasitism.md` — stem parasites
- `11_plant_adaptations/` — parasitism adaptations
- `17_conservation/` — threatened species
