---
title: Relationship Records — Calabash Bat Pollination (Bignoniaceae)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: calabash_bat_pollination
document_type: dataset
evidence_type: observational
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/calabash_bat_pollination.md
---

# Calabash Bat Pollination (Bignoniaceae)

This cluster records the relationships of calabash trees (*Crescentia cujete* L. and relatives, Bignoniaceae) — Neotropical trees with large, pale, night-blooming, bat-pollinated flowers and hard-shelled fruit — plus other bat-pollinated trees of the same family (e.g., *Parmentiera*, *Kigelia*). This is another example of chiropterophily in the Neotropics, complementing agave/columnar cactus bat pollination.

## Taxonomic placement and floral syndrome

### R-calabash-01
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** BELONGS_TO
- **Object:** taxon:Bignoniaceae
- **Qualifiers:** rank=species; note=calabash_tree; Neotropical; fruit_used_for_utensils_and_music
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Bignoniaceae in Lamiales)
- **Confidence:** high

### R-calabash-02
- **Subject:** taxon:Bignoniaceae
- **Relationship:** BELONGS_TO
- **Object:** order:Lamiales
- **Qualifiers:** note=includes_bignoniads,_mints,_Verbenaceae_s.l.
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016
- **Confidence:** high

### R-calabash-03
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** HAS_TRAIT
- **Object:** trait:chiropterophilous_flower_syndrome
- **Qualifiers:** note=large_flower,_pale_color,_night_blooming,_copious_nectar,_no_strong_scent_needed; see `bat_pollination_agave_columnar_cacti.md`
- **Evidence:** observational
- **Source:** bat pollination literature
- **Confidence:** high

### R-calabash-04
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** POLLINATED_BY
- **Object:** fauna:nectar_bats (Glossophaga, Anoura, etc.)
- **Qualifiers:** note=small_to_medium-sized_bats; flower_opening_coordinated_with_bat_activity
- **Evidence:** observational
- **Source:** Bignoniaceae pollination studies
- **Confidence:** medium

### R-calabash-05
- **Subject:** taxon:Kigelia_africana (sausage tree)
- **Relationship:** HAS_TRAIT
- **Object:** trait:chiropterophilous_flower_syndrome
- **Qualifiers:** note=African_Bignoniaceae; large_brown_flowers_on_long_peduncles; bat_poller_in_sub-Saharan_Africa
- **Evidence:** observational
- **Source:** African pollination literature
- **Confidence:** medium

## Ecology and uses

### R-calabash-06
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** HAS_TRAIT
- **Object:** trait:hard_shelled_fruit
- **Qualifiers:** note=fruit_is_a_large_hard_gourd-like_capsule; used_traditionally_for_containers,_musical_instruments_(maracas),_and_carving
- **Evidence:** observational
- **Source:** ethnobotany literature
- **Confidence:** high

### R-calabash-07
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_dry_forest_and_savanna
- **Qualifiers:** note=drought-tolerant; often_planted_as_ornamental_or_fence
- **Evidence:** observational
- **Source:** botanical literature
- **Confidence:** high

### R-calabash-08
- **Subject:** taxon:Crescentia_cujete
- **Relationship:** USED_FOR
- **Object:** use:utilitarian (containers, instruments)
- **Qualifiers:** evidence_level=traditional_use; note=fruit_shell_traditional_use_well_documented; medicinal_uses_reported_but_less_established
- **Evidence:** traditional-knowledge
- **Source:** ethnobotany literature
- **Confidence:** medium

## Linked corpus documents

- `bat_pollination_agave_columnar_cacti.md` — chiropterophily in agaves/cacti
- `coevolution_pollinator_syndrome.md` — floral syndromes
- `yucca_moth_pollination.md` — another specialized mutualism
- `18_plant_geography/` — Neotropical distribution
