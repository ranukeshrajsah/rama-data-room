---
title: "Relationship Records — Plant Mating Systems: Dioecy, Gynodioecy, and Breeding Systems"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/plant_mating_systems.md
document_type: document
last_reviewed: 2026-11-30
domain: 24_knowledge_graph
subdomain: relationship_records
topic: plant_mating_systems
evidence_type: comparative
confidence: high
sources: see References section
---

# Plant Mating Systems — Dioecy, Gynodioecy, and Breeding Systems

This cluster records the relationships of **plant mating systems** — the patterns of sexual reproduction in plants — including dioecy (separate male/female plants), monoecy, gynodioecy (female + hermaphrodite), andromonoecy, self-incompatibility, and apomixis. Mating system diversity is a major axis of plant reproductive evolution and has implications for pollination, gene flow, and breeding.

## Mating system diversity

### R-mating-01
- **Subject:** trait:mating_systems
- **Relationship:** HAS_TRAIT
- **Object:** trait:mating_system_diversity
- **Qualifiers:** systems=dioecy_(separate_sexes),_monoecy_(both_on_same_plant),_gynodioecy_(female+hermaphrodite),_andromonoecy_(male+hermaphrodite),_hermaphroditism_(self-compatible_or_incompatible)
- **Evidence:** comparative
- **Source:** mating system literature (Renner; Barrett)
- **Confidence:** high

### R-mating-02
- **Subject:** trait:dioecy
- **Relationship:** HAS_TRAIT
- **Object:** trait:separate_male_and_female_plants
- **Qualifiers:** note=dioecy_is_less_common_in_angiosperms_(~5-6%)_than_in_animals_but_more_common_than_once_thought; see `domestication_yam.md` for_Dioscorea_dioecy
- **Evidence:** comparative
- **Source:** dioecy literature
- **Confidence:** high

### R-mating-03
- **Subject:** trait:gynodioecy
- **Relationship:** HAS_TRAIT
- **Object:** trait:female_and_hermaphrodite_coexistence
- **Qualifiers:** note=gynodioecy=population_has_female(plants_with_only_female_flowers)_and_hermaphrodite(plants_with_both)_individuals; found_in_many_herbs
- **Evidence:** comparative
- **Source:** mating system literature
- **Confidence:** high

## Self-incompatibility and outcrossing

### R-mating-04
- **Subject:** trait:self_incompatibility
- **Relationship:** HAS_TRAIT
- **Object:** trait:genetic_self-incompatibility
- **Qualifiers:** note=self-incompatible_plants_reject_their_own_pollen; promotes_outcrossing_and_maintains_genetic_diversity; S-RNase_and_S-locus_systems
- **Evidence:** comparative
- **Source:** self-incompatibility literature
- **Confidence:** high

### R-mating-05
- **Subject:** trait:mating_systems
- **Relationship:** HAS_TRAIT
- **Object:** trait:outcrossing_vs_selfing
- **Qualifiers:** note=plants_range_from_strict_outcrossers_to_obligate_selfers; selfing_common_in_weeds_and_some_crops; see `apomixis_seedless_reproduction.md` for_asexual_alternative
- **Evidence:** comparative
- **Source:** mating system literature
- **Confidence:** high

## Examples in crops and wild plants

### R-mating-06
- **Subject:** taxon:Dioscorea (yams)
- **Relationship:** HAS_TRAIT
- **Object:** trait:dioecy
- **Qualifiers:** note=yams_are_dioecious; see `domestication_yam.md`
- **Evidence:** comparative
- **Source:** yam biology literature
- **Confidence:** high

### R-mating-07
- **Subject:** taxon:Actinidia (kiwifruit)
- **Relationship:** HAS_TRAIT
- **Object:** trait:dioecy
- **Qualifiers:** note=kiwifruit_is_dioecious; separate_male_and_female_plants_required_for_fruit_set; see `buzz_pollination.md`
- **Evidence:** comparative
- **Source:** kiwifruit biology literature
- **Confidence:** high

### R-mating-08
- **Subject:** taxon:Salix (willows)
- **Relationship:** HAS_TRAIT
- **Object:** trait:dioecy
- **Qualifiers:** note=willows_are_dioecious; separate_male_and_female_plants; important_for_pioneer_vegetation; see `arctic_alpine_flagship_species.md`
- **Evidence:** comparative
- **Source:** willow biology literature
- **Confidence:** high

### R-mating-09
- **Subject:** trait:mating_systems
- **Relationship:** HAS_TRAIT
- **Object:** trait:pollination_system_interaction
- **Qualifiers:** note=mating_systems_interact_with_pollination_mechanisms; dioecious_plants_may_have_separate_male/female_flower_syndromes; see `coevolution_pollinator_syndrome.md`
- **Evidence:** comparative
- **Source:** pollination biology literature
- **Confidence:** high

## Evolutionary significance

### R-mating-10
- **Subject:** trait:mating_systems
- **Relationship:** HAS_TRAIT
- **Object:** trait:evolutionary_transitions
- **Qualifiers:** note=mating_systems_evolve_repeatedly; dioecy_has_evolved_many_times_independently; gynodioecy_may_be_transitional
- **Evidence:** comparative + phylogenomic
- **Source:** mating system evolution literature
- **Confidence:** high

## Linked corpus documents

- `apomixis_seedless_reproduction.md` — asexual reproduction
- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `domestication_yam.md` — dioecious crop
- `04_plant_evolution/` — reproductive evolution
