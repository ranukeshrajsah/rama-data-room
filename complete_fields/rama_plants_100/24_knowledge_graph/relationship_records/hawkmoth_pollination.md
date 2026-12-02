---
title: Relationship Records — Hawkmoth (Sphingid) Pollination
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: hawkmoth_pollination
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/hawkmoth_pollination.md
---

# Hawkmoth (Sphingid) Pollination

This cluster records the relationships of hawkmoth pollination — **sphingophily** — a pollination syndrome involving large, pale, tubular, night-blooming flowers with copious nectar at the base, visited by hovering hawkmoths (Sphingidae). It includes the famous Darwin–Wallace prediction of *Xanthopan morganii praedicta* pollinating *Angraecum sesquipedale*, plus species like *Silene noctiflora*, *Nicotiana*, *Datura*, and *Petunia*.

## The syndrome

### R-hawkmoth-01
- **Subject:** process:hawkmoth_pollination (sphingophily)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:pollination
- **Qualifiers:** syndrome=large_pale_tubular_night_flowers_with_copious_nectar; pollinators=hawkmoths_(Sphingidae)
- **Evidence:** comparative
- **Source:** pollination syndrome literature
- **Confidence:** high

### R-hawkmoth-02
- **Subject:** trait:hawkmoth_pollinated_flowers
- **Relationship:** HAS_TRAIT
- **Object:** trait:floral_morphology
- **Qualifiers:** note=long_corolla_tube,_white_or_pale,_strong_fragrance,_copious_nectar_at_base,_sturdy_structure_for_hovering
- **Evidence:** comparative
- **Source:** pollination syndrome literature; `coevolution_pollinator_syndrome.md`
- **Confidence:** high

## Classic coevolutionary case

### R-hawkmoth-03
- **Subject:** taxon:Angraecum_sesquipedale (Darwin's star orchid)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Xanthopan_morganii_praedicta (star hawkmoth)
- **Qualifiers:** note=corolla_spur_reaches_~30_cm; Darwin_predicted_moth_existence_before_discovery_(1862); classic_coevolution_example
- **Evidence:** historical + observational
- **Source:** Darwin 1862; hawkmoth literature
- **Confidence:** high

### R-hawkmoth-04
- **Subject:** taxon:Angraecum_sesquipedale
- **Relationship:** HAS_TRAIT
- **Object:** trait:extremely_long_cornucopia_spur
- **Qualifiers:** note=nectar_spur_up_to_~30-35_cm; only_reachable_by_long-tongued_hawkmoth; extreme_specialization
- **Evidence:** observational
- **Source:** orchid pollination literature
- **Confidence:** high

## Other sphingophilous plants

### R-hawkmoth-05
- **Subject:** taxon:Silene_noctiflora (night-flowering catchfly)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hawkmoths
- **Qualifiers:** note=night-blooming,_fragrant,_long_corolla; also_pollinated_by_day-flying_insects_as_backup
- **Evidence:** observational
- **Source:** Caryophyllaceae pollination literature
- **Confidence:** high

### R-hawkmoth-06
- **Subject:** taxon:Nicotiana_alata and relatives (flowering tobacco)
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hawkmoths
- **Qualifiers:** note=evening-blooming,_fragrant,_tubular_flowers; classic_model_species_for_sphingophily_studies
- **Evidence:** observational
- **Source:** Solanaceae pollination literature
- **Confidence:** high

### R-hawkmoth-07
- **Subject:** taxon:Datura_wrightii and relatives
- **Relationship:** POLLINATED_BY
- **Object:** fauna:hawkmoths
- **Qualifiers:** note=large_white_fragrant_night_flowers; strong_sphingophily; also_visited_by_bats_and_moths
- **Evidence:** observational
- **Source:** Solanaceae pollination literature
- **Confidence:** high

## Ecology and coevolution

### R-hawkmoth-08
- **Subject:** process:hawkmoth_pollination
- **Relationship:** HAS_TRAIT
- **Object:** trait:coevolutionary_arms_race
- **Qualifiers:** note=corolla_tube_length_and_moth_proboscis_length_co-vary; examples=Angraecum,_Nicotiana; see `coevolution_pollinator_syndrome.md`
- **Evidence:** comparative
- **Source:** coevolution literature (Nilsson; Johnson & Steiner)
- **Confidence:** high

### R-hawkmoth-09
- **Subject:** process:hawkmoth_pollination
- **Relationship:** HAS_TRAIT
- **Object:** trait:nectar_guides_and_ultraviolet_patterns
- **Qualifiers:** note=UV_reflectance_patterns_guide_moths_to_nectar; invisible_to_humans
- **Evidence:** comparative
- **Source:** floral signaling literature
- **Confidence:** medium

## Linked corpus documents

- `coevolution_pollinator_syndrome.md` — pollination syndromes
- `euglossine_bee_orchid_pollination.md` — orchid pollination comparison
- `orchid_mycorrhiza.md` — orchid biology
- `11_plant_adaptations/` — floral adaptations
