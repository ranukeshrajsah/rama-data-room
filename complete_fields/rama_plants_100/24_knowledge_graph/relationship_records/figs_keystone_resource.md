---
title: Relationship Records — Figs as Keystone Resources and Forest Ecology
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: figs_keystone_resource
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/figs_keystone_resource.md
---

# Figs as Keystone Resources in Tropical Forests

This cluster records the ecological relationships of figs (*Ficus* spp., Moraceae) as **keystone resources** in tropical forests — beyond the fig–fig wasp pollination mutualism detailed in `fig_wasp_pollination.md`. Figs produce fruit year-round or asynchronously relative to most trees, making them critical fallback food for hundreds of frugivore species, and many fig species are **hemiepiphytes** with distinctive growth forms.

## The fig–fig wasp mutualism context

### R-figkey-01
- **Subject:** taxon:Ficus
- **Relationship:** POLLINATED_BY
- **Object:** fauna:agaonid_wasps
- **Qualifiers:** note=obligate_mutualism; see `fig_wasp_pollination.md` for full treatment
- **Evidence:** comparative
- **Source:** `fig_wasp_pollination.md`
- **Confidence:** high

## Keystone resource ecology

### R-figkey-02
- **Subject:** taxon:Ficus
- **Relationship:** HAS_TRAIT
- **Object:** trait:asynchronous_year_round_fruiting
- **Qualifiers:** note=many_species_fruit_asynchronously_or_year-round_when_most_forest_trees_have_seasonal_gaps; consequence=critical_fallback_food_during_lean_seasons
- **Evidence:** observational
- **Source:** tropical frugivore ecology literature (Levey; Janzen)
- **Confidence:** high

### R-figkey-03
- **Subject:** taxon:Ficus
- **Relationship:** DISPERSED_BY
- **Object:** fauna:birds_and_mammals (generalist frugivores)
- **Qualifiers:** note=broad_frugivore_base_including_birds,_bats,_monkeys,_rodents; figs_support_high_frugivore_diversity
- **Evidence:** observational
- **Source:** tropical frugivory literature
- **Confidence:** high

### R-figkey-04
- **Subject:** taxon:Ficus (many species)
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_subtropical_forests
- **Qualifiers:** note=strangler_figs_are_hemiepiphytes_starting_in_canopy_and_sending_roots_down_to_ground; free-standing_figs_also_common
- **Evidence:** observational
- **Source:** Ficus ecology literature
- **Confidence:** high

### R-figkey-05
- **Subject:** taxon:Ficus (strangler species)
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiepiphytic_strangler_growth_form
- **Qualifiers:** mechanism=germinate_in_host_canopy,_send_roots_down; consequence=eventually_outrank_and_kill_host_("strangler fig")
- **Evidence:** observational
- **Source:** tropical forest ecology literature
- **Confidence:** high

## Reproductive diversity and specialization

### R-figkey-06
- **Subject:** taxon:Ficus
- **Relationship:** HAS_TRAIT
- **Object:** trait:dioecy_and_monoecy_diversity
- **Qualifiers:** note=genus_contains_monoecious,_dioecious,_and_andromonoecious_species; reproductive_diversity_supports_wasp_specialization
- **Evidence:** comparative
- **Source:** Ficus biology literature
- **Confidence:** high

### R-figkey-07
- **Subject:** taxon:Ficus
- **Relationship:** HAS_TRAIT
- **Object:** trait:active_pollination_and_seed_parasitism
- **Qualifiers:** note=some_fig_wasp_species_actively_pollinate_(vs_passive); some_wasps_also_parasitize_other_figs'_wasps_or_seeds
- **Evidence:** comparative
- **Source:** fig wasp biology literature
- **Confidence:** medium
- **Notes:** Active pollination (wasps pushing pollen onto stigmas) is documented in some fig species; the degree of active vs. passive pollination varies.

## Uses and threats

### R-figkey-08
- **Subject:** taxon:Ficus
- **Relationship:** USED_FOR
- **Object:** use:food
- **Qualifiers:** evidence_level=established_agronomic; note=many_species_edible; major_figs_included_in_crop_species_catalogue
- **Evidence:** observational
- **Source:** ethnobotany literature; `25_datasets_and_catalogues/crop_species_catalogue.md`
- **Confidence:** high

### R-figkey-09
- **Subject:** taxon:Ficus
- **Relationship:** THREATENED_BY
- **Object:** process:tropical_deforestation_and_habitat_loss
- **Qualifiers:** note=figs_are_dependent_on_wasp_mutualists; fragmentation_can_break_mutualism_and_reduce_fruiting
- **Evidence:** observational
- **Source:** tropical conservation literature
- **Confidence:** high

## Linked corpus documents

- `fig_wasp_pollination.md` — the obligate mutualism
- `coevolution_pollinator_syndrome.md` — mutualism ecology
- `epiphytic_cacti.md` — hemiepiphytes
- `10_plant_ecology/` — tropical forest ecology
