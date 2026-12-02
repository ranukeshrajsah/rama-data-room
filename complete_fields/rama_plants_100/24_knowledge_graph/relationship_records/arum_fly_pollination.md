---
title: Relationship Records — Arum (Araceae) Fly Pollination and Thermogenesis
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: arum_fly_pollination
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/arum_fly_pollination.md
---

# Arum (Araceae) Fly Pollination and Thermogenesis

This cluster records the relationships of **arum lily** and related aroid pollination systems — a remarkable pollination mechanism involving temporary fly traps, scent mimicry of carrion or dung, and **thermogenesis** (heat production) to volatilize scent compounds. Includes *Arum*, *Arum italicum*, *Amorphophallus*, *Philodendron*, *Symplocarpus* (skunk cabbage), and related aroids.

## The pollination mechanism

### R-arum-01
- **Subject:** taxon:Arum_italicum (arum lily)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:flies (carrion/dung flies)
- **Qualifiers:** note=temporary_fly_trap; flies_enter_flower,_get_trapped_overnight,_escape_next_day_pollinating_other_flowers; see `coevolution_pollinator_syndrome.md`
- **Evidence:** observational + experimental
- **Source:** arum pollination literature (Proctor; Kjellsson & Riini)
- **Confidence:** high

### R-arum-02
- **Subject:** taxon:Arum_italicum
- **Relationship:** HAS_TRAIT
- **Object:** trait:thermogenesis_and_scent_emission
- **Qualifiers:** mechanism=spadix_heats_up_(thermogenesis),_volatilizing_amines_and_other_scents_that_mimic_carrion_or_dung; attracts_flies
- **Evidence:** direct-experimental
- **Source:** thermogenesis literature (Seymour; Skubatz)
- **Confidence:** high

### R-arum-03
- **Subject:** taxon:Araceae (arum family)
- **Relationship:** HAS_TRAIT
- **Object:** trait:spadix_and_spathe_inflorescence
- **Qualifiers:** note=characteristic_spadix_(fleshy_axis)_surrounded_by_spathe_(modified_leaf); pollinators_trapped_in_flower_chamber
- **Evidence:** comparative
- **Source:** Araceae morphology literature
- **Confidence:** high

### R-arum-04
- **Subject:** taxon:Symplocarpus foetidus (skunk cabbage)
- **Relationship:** HAS_TRAIT
- **Object:** trait:thermogenesis_for_early_spring_bloom
- **Qualifiers:** note=produces_heat_to_melt_snow_and_attract_pollinators_in_early_spring; one_of_few_thermogenic_plants
- **Evidence:** direct-experimental
- **Source:** thermogenesis literature
- **Confidence:** high

### R-arum-05
- **Subject:** taxon:Amorphophallus titanum (corpse flower)
- **Relationship:** HAS_TRAIT
- **Object:** trait:massive_thermogenic_carrion_mimicry
- **Qualifiers:** note=largest_unbranched_inflorescence; emits_carrion_odor_and_heat_to_attract_flies_and_beetles; blooms_rarely
- **Evidence:** observational
- **Source:** Amorphophallus biology literature
- **Confidence:** high

## Evolutionary and ecological significance

### R-arum-06
- **Subject:** taxon:Araceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_pollination_mechanisms
- **Qualifiers:** note=different_arum_species_use_flies,_beetles,_or_both; some_use_deceptive_scents; see `coevolution_pollinator_syndrome.md`
- **Evidence:** comparative
- **Source:** Araceae pollination literature
- **Confidence:** high

### R-arum-07
- **Subject:** process:thermogenesis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:pollination
- **Qualifiers:** note=thermogenesis_serves_multiple_functions:_scent_volatilization,_pollinator_attraction,_and_in_some_species_early_spring_bloom
- **Evidence:** comparative
- **Source:** thermogenesis literature
- **Confidence:** high

## Distribution

### R-arum-08
- **Subject:** taxon:Araceae
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_forests
- **Qualifiers:** note=mostly_tropical_aroids; many_epiphytic_or_understory; Arum_is_Mediterranean
- **Evidence:** observational
- **Source:** Araceae ecology literature
- **Confidence:** high

## Linked corpus documents

- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `hawkmoth_pollination.md` — another specialized pollination
- `epiphyte_airplants_tillandsia.md` — epiphytic monocots
- `domestication_taro_cocoyam.md` — Araceae family
