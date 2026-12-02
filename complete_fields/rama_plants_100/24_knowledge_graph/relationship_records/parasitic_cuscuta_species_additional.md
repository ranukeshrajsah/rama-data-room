---
title: "Relationship Records — Parasitic Plants: Cuscuta Species and Dodder"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_cuscuta_species_additional.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_cuscuta_species
evidence_type: direct-experimental
confidence: high
sources: see References section
---

# Parasitic Plants: Cuscuta Species (Dodder)

This cluster records additional species-level relationships of **dodder** (*Cuscuta* spp., family Convolvulaceae) beyond the general dodder record in `parasitic_dodder.md`. It covers specific species with different host ranges and adaptations: *C. campestris*, *C. epithymum*, *C. australis*, *C. japonica*, *C. reflexa*, and *C. pentagona*. Dodder species vary in host specificity, stem anatomy, and ecological impact.

## Taxonomic placement

### R-cus-01
- **Subject:** taxon:Cuscuta
- **Relationship:** BELONGS_TO
- **Object:** taxon:Convolvulaceae
- **Qualifiers:** rank=genus; note=~200_species_estimates_vary; obligate_stem_parasites; cosmopolitan_distribution
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Convolvulaceae taxonomy (APG IV 2016)
- **Confidence:** high

### R-cus-02
- **Subject:** taxon:Cuscuta campestris
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cuscuta
- **Qualifiers:** rank=species; note=one_of_most_widespread_and_host-generalist_dodder_species
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-cus-03
- **Subject:** taxon:Cuscuta epithymum
- **Relationship:** BELONGS_TO
- **Object:** taxon:Cuscuta
- **Qualifiers:** rank=species; note=common_in_Europe_and_western_Asia; parasitic_on_heathland_plants
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

## Species-specific host ranges

### R-cus-04
- **Subject:** taxon:Cuscuta campestris
- **Relationship:** PARASITIZES
- **Object:** taxon:extremely_broad_host_range_(hundreds_of_species_across_many_families)
- **Qualifiers:** host_range=one_of_the_most_host-generalist_dodder_species; parasitizes_crops_(tomato,_potato,_alfalfa),_weeds,_and_wild_plants
- **Evidence:** observational
- **Source:** Cuscuta host range literature
- **Confidence:** high

### R-cus-05
- **Subject:** taxon:Cuscuta epithymum
- **Relationship:** PARASITIZES
- **Object:** taxon:Ericaceae_(Calluna,_Erica),_Fabaceae,_and_other_heathland_plants
- **Qualifiers:** host_range=primarily_woody_and_herbaceous_plants_in_heathlands_and_open_habitats; relatively_host-specific_compared_to_C._campestris
- **Evidence:** observational
- **Source:** Cuscuta ecology literature
- **Confidence:** high

### R-cus-06
- **Subject:** taxon:Cuscuta australis
- **Relationship:** PARASITIZES
- **Object:** taxon:diverse_hosts_in_Australia_and_Pacific
- **Qualifiers:** host_range=broad_among_Australian_and_Pacific_plants; major_pest_in_some_regions
- **Evidence:** observational
- **Source:** Cuscuta literature
- **Confidence:** medium

### R-cus-07
- **Subject:** taxon:Cuscuta japonica
- **Relationship:** PARASITIZES
- **Object:** taxon:East_Asian_crops_and_wild_plants
- **Qualifiers:** host_range=East_Asian_plants; pest_in_some_crops
- **Evidence:** observational
- **Source:** Cuscuta literature
- **Confidence:** medium

### R-cus-08
- **Subject:** taxon:Cuscuta reflexa
- **Relationship:** PARASITIZES
- **Object:** taxon:legumes_and_other_crops_in_Asia
- **Qualifiers:** host_range=primarily_legumes_(Fabaceae); major_pest_in_Asian_agriculture
- **Evidence:** observational
- **Source:** Cuscuta literature
- **Confidence:** high

### R-cus-09
- **Subject:** taxon:Cuscuta pentagona (five-angled dodder)
- **Relationship:** PARASITIZES
- **Object:** taxon:North_American_crops_and_wild_plants
- **Qualifiers:** host_range=broad_among_North_American_plants; common_pest_in_agriculture
- **Evidence:** observational
- **Source:** Cuscuta literature
- **Confidence:** high

## Parasitism mechanics

### R-cus-10
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:stem_parasitism_via_haustoria
- **Qualifiers:** mechanism=stem_wrapping_around_host; haustoria_penetrate_host_stem_and_connect_to_phloem_and_xylem; parasite_obtains_carbohydrates,_water,_and_minerals_from_host
- **Evidence:** direct-experimental
- **Source:** Cuscuta physiology literature
- **Confidence:** high

### R-cus-11
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:reduced_leaves_and_no_roots_after_germination
- **Qualifiers:** note=seedlings_have_roots_briefly_for_host_finding; after_attachment,_roots_die_and_plant_depends_entirely_on_host; leaves_reduced_to_scales
- **Evidence:** observational
- **Source:** Cuscuta morphology literature
- **Confidence:** high

### R-cus-12
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:host_finding_via_chemical_and_visual_cues
- **Qualifiers:** mechanism=seedlings_grow_toward_host_plants_using_light,_chemical,_and_touch_cues; circumnutation_helps_find_hosts; host_selection_can_be_species-specific
- **Evidence:** direct-experimental
- **Source:** Cuscuta host-finding literature
- **Confidence:** high

### R-cus-13
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** HAS_TRAIT
- **Object:** trait:some_photosynthetic_capacity
- **Qualifiers:** note=Cuscuta_has_reduced_photosynthesis_but_retains_some_chlorophyll; carbon_may_be_partially_self-produced_but_mostly_from_host; "hemiparasitic"characteristics_in_some_species
- **Evidence:** direct-experimental
- **Source:** Cuscuta physiology literature
- **Confidence:** high

## Host impact and management

### R-cus-14
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** THREATENS
- **Object:** taxon:agricultural_crops_and_wild_plants
- **Qualifiers:** impact=yield_reduction,_crop_loss,_weed_spread; management=cultural_control,_herbicides,_biological_control,_resistant_cultivars; some_species_are_major_agricultural_pests
- **Evidence:** observational + agricultural studies
- **Source:** Cuscuta management literature
- **Confidence:** high

### R-cus-15
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:insects_that_feed_on_dodder
- **Qualifiers:** note=some_insects_are_dodder_specialists; dodder_can_host_herbivores_that_may_affect_host_plants_too
- **Evidence:** observational
- **Source:** Cuscuta ecology literature
- **Confidence:** low
- **Notes:** Dodder-insect interactions are poorly studied — research gap.

## Reproduction and dispersal

### R-cus-16
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** PRODUCES
- **Object:** product:tiny_seeds
- **Qualifiers:** seed_size=very_small; seeds_can_survive_in_soil_for_years; dispersal_by_water,_wind,_and_contaminated_seed
- **Evidence:** observational
- **Source:** Cuscuta reproductive biology literature
- **Confidence:** high

### R-cus-17
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects_(flies,_bees)
- **Qualifiers:** mechanism=small_white_or_pink_flowers; insect_pollination; some_species_self-compatible
- **Evidence:** observational
- **Source:** Cuscuta pollination literature
- **Confidence:** medium

## Evolution and diversity

### R-cus-18
- **Subject:** taxon:Cuscuta
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:Convolvulaceae_(photosynthetic_ancestors)
- **Qualifiers:** note=dodder_evolved_from_photosynthetic_bindweed_ancestors; parasitism_is_a_derived_trait; lost_roots_and_leaves_during_evolution
- **Evidence:** comparative phylogenetic
- **Source:** Cuscuta evolution literature
- **Confidence:** high

### R-cus-19
- **Subject:** taxon:Cuscuta spp.
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:cosmopolitan_distribution
- **Qualifiers:** range=worldwide_from_tropics_to_temperate_regions; some_species_are_cosmopolitan_weeds
- **Evidence:** observational
- **Source:** Cuscuta distribution literature
- **Confidence:** high

## Linked corpus documents

- `parasitic_dodder.md` — general dodder record
- `parasitic_orebanche_striga.md` — root parasites
- `mistletoe_parasitism.md` — stem parasites
- `14_agricultural_botany/` — crop pests
- `11_plant_adaptations/` — parasitism adaptations
