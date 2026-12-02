---
title: Relationship Records — Arceuthobium Dwarf Mistletoes
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_arceuthobium
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_arceuthobium.md
---

# Arceuthobium — Dwarf Mistletoes of Conifers

This cluster records the relationships of **Arceuthobium** (dwarf mistletoes, family Santalaceae, subfamily? see notes) — a genus of ~50 stem hemiparasitic species parasitic on conifers, causing serious forest damage in North America. They are the most damaging mistletoes economically and are famous for explosive seed dispersal.

## Taxonomic placement

### R-arceuth-01
- **Subject:** taxon:Arceuthobium
- **Relationship:** BELONGS_TO
- **Object:** taxon:Santalaceae (or Viscaceae clade)
- **Qualifiers:** rank=genus; approx_species=50; note=family_placement_debated_(Santalaceae_sensu_APG_IV_includes_former_Viscaceae); dwarf_mistletoes
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016; mistletoe taxonomy literature
- **Confidence:** medium
- **Notes:** Arceuthobium is in the Santalaceae family sensu lato (APG IV), within the former Viscaceae clade; some treatments separate Viscaceae.

### R-arceuth-02
- **Subject:** taxon:Arceuthobium
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiparasitism
- **Qualifiers:** note=stem_hemiparasite; photosynthesizes_but_extracts_water_and_minerals_from_host_via_haustoria; see `mistletoe_parasitism.md`
- **Evidence:** comparative
- **Source:** mistletoe biology literature
- **Confidence:** high

## Host relationships and damage

### R-arceuth-03
- **Subject:** taxon:Arceuthobium
- **Relationship:** PARASITIZES
- **Object:** taxon:conifers (Pinus, Picea, Abies, Larix, Pseudotsuga, Tsuga)
- **Qualifiers:** note=highly_host_specific; each_species_typically_parasitizes_one_or_few_conifer_species; see `parasitic_hemiparasitic_mistletoes.md`
- **Evidence:** observational
- **Source:** dwarf mistletoe literature
- **Confidence:** high

### R-arceuth-04
- **Subject:** taxon:Arceuthobium_doug-lasii
- **Relationship:** PARASITIZES
- **Object:** taxon:Pseudotsuga_menziesii (Douglas-fir)
- **Qualifiers:** note=one_of_most_damaging_species; causes_witches'_brooms_and_tree_death
- **Evidence:** observational
- **Source:** forest pathology literature
- **Confidence:** high

### R-arceuth-05
- **Subject:** taxon:Arceuthobium
- **Relationship:** THREATENED_BY
- **Object:** process:forest_economics_impact
- **Qualifiers:** note=dwarf_mistletoes_are_among_most_economically_damaging_forest_parasites_in_North_America; reduce_timber_quality_and_tree_vigor
- **Evidence:** observational
- **Source:** forest pathology literature
- **Confidence:** high

## Seed dispersal and infection

### R-arceuth-06
- **Subject:** taxon:Arceuthobium
- **Relationship:** HAS_TRAIT
- **Object:** trait:explosive_seed_dispersal
- **Qualifiers:** mechanism=ripe_fruits_explode,_ejecting_sticky_seeds_up_to_~15_m; seeds_adhereto_host_bark; unique_among_mistletoes
- **Evidence:** observational
- **Source:** dwarf mistletoe literature
- **Confidence:** high

### R-arceuth-07
- **Subject:** taxon:Arceuthobium
- **Relationship:** HAS_TRAIT
- **Object:** trait:endophytic_systemic_growth
- **Qualifiers:** note=mycelium-like_system_grows_within_host_tissue_for_years_before_producing_visible_shoots; makes_detection_and_management_difficult
- **Evidence:** observational
- **Source:** dwarf mistletoe biology literature
- **Confidence:** high

## Pollination and reproduction

### R-arceuth-08
- **Subject:** taxon:Arceuthobium
- **Relationship:** POLLINATED_BY
- **Object:** fauna:wind
- **Qualifiers:** note=flowers_are_small_and_likely_wind-pollinated; dioecious_species_common
- **Evidence:** observational
- **Source:** dwarf mistletoe literature
- **Confidence:** medium

## Linked corpus documents

- `mistletoe_parasitism.md` — hemiparasitic mistletoes
- `parasitic_hemiparasitic_mistletoes.md` — other mistletoe genera
- `13_plant_pathology/` — forest pathology
- `04_plant_evolution/` — parasitism evolution
