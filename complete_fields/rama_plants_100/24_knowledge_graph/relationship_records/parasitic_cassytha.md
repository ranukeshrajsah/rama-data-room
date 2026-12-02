---
title: Relationship Records — Cassytha (Laurel Dodder)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_cassytha
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_cassytha.md
---

# Cassytha — Laurel Dodder (Vine-Like Stem Parasite)

This cluster records the relationships of **Cassytha** (family Lauraceae) — a genus of ~20–50 species (estimates vary) of leafless, twining, stem-parasitic vines found in tropical and subtropical regions worldwide. Unlike *Cuscuta* (dodder, Convolvulaceae), *Cassytha* retains some leaves early in development and belongs to the laurel family — a remarkable case of convergent evolution of parasitic habit.

## Taxonomic placement and convergence

### R-cassytha-01
- **Subject:** taxon:Cassytha
- **Relationship:** BELONGS_TO
- **Object:** taxon:Lauraceae
- **Qualifiers:** rank=genus; note=leafless_or_nearly_leafless_vines; approx_species=20-50; pantropical
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-cassytha-02
- **Subject:** taxon:Cassytha
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_parasitism_with_Cuscuta
- **Qualifiers:** note=both_are_leafless_twining_stem_parasites_but_in_different_families; see `parasitic_cuscuta_species_additional.md`,_`parasitic_dodder.md`
- **Evidence:** comparative
- **Source:** parasitic plant evolution literature
- **Confidence:** high

### R-cassytha-03
- **Subject:** taxon:Cassytha_filiformis (love vine)
- **Relationship:** HAS_TRAIT
- **Object:** trait:orange_twining_vine_with_haustoria
- **Qualifiers:** note=orange_or_yellow_twining_vines; haustoria_attach_to_host_stems; retains_some_leaves_early_but_is_largely_parasitic
- **Evidence:** observational
- **Source:** Cassytha biology literature
- **Confidence:** high

## Host relationships

### R-cassytha-04
- **Subject:** taxon:Cassytha_filiformis
- **Relationship:** PARASITIZES
- **Object:** taxon:diverse_plant_hosts
- **Qualifiers:** note=broad_host_range_including_trees,_shrubs,_and_other_vines; see `mistletoe_parasitism.md` for_hemiparasitism_comparison
- **Evidence:** observational
- **Source:** Cassytha ecology literature
- **Confidence:** medium

### R-cassytha-05
- **Subject:** taxon:Cassytha
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiparasitism_or_holoparasitism_debate
- **Qualifiers:** note=degree_of_parasitism_debated; retains_some_photosynthetic_capacity_but_depends_heavily_on_host; classification_varies
- **Evidence:** disputed-interpretation
- **Source:** parasitic plant literature
- **Confidence:** medium
- **Notes:** Whether Cassytha is a hemiparasite or holoparasite is debated; it retains some leaves but is heavily dependent on hosts.

## Reproduction and dispersal

### R-cassytha-06
- **Subject:** taxon:Cassytha_filiformis
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects
- **Qualifiers:** note=small_white_flowers; insect-pollinated; self-compatible
- **Evidence:** observational
- **Source:** Cassytha biology literature
- **Confidence:** medium

### R-cassytha-07
- **Subject:** taxon:Cassytha
- **Relationship:** HAS_TRAIT
- **Object:** trait:berry_dispersal_by_animals
- **Qualifiers:** note=produces_berries_dispersed_by_birds_and_mammals; new_infections_established_when_seeds_land_on_host
- **Evidence:** observational
- **Source:** Cassytha ecology literature
- **Confidence:** medium

## Distribution and ecology

### R-cassytha-08
- **Subject:** taxon:Cassytha
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_tropics_and_subtropics
- **Qualifiers:** note=pantropical_distribution; common_in_tropical_forests,_savannas,_and_disturbed_areas
- **Evidence:** observational
- **Source:** Cassytha biogeography literature
- **Confidence:** high

### R-cassytha-09
- **Subject:** taxon:Cassytha
- **Relationship:** THREATENED_BY
- **Object:** process:agricultural_impact_as_weed
- **Qualifiers:** note=can_be_agricultural_weed_parasitizing_crops; management_difficult_due_to_clinging_growth
- **Evidence:** observational
- **Source:** weed science literature
- **Confidence:** medium

## Linked corpus documents

- `parasitic_dodder.md` — Cuscuta
- `parasitic_cuscuta_species_additional.md` — additional Cuscuta
- `parasitic_hemiparasitic_mistletoes.md` — hemiparasitic mistletoes
- `04_plant_evolution/` — convergent evolution of parasitism
