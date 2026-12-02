---
title: Relationship Records — Additional Ant–Plant Mutualisms
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: ant_plant_additional
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/ant_plant_additional_genera.md
---

# Additional Ant–Plant Mutualisms — Beyond Cecropia/Macaranga

This cluster records ant–plant mutualisms in genera NOT covered in `acacia_ant_mutualism.md` or `ant_plant_mutualisms_other_genera.md`: **Myrmecophila** (ant-plants in Orchidaceae), **Markea** (Solanaceae), **Tococa** (Melastomataceae), **Cordia alliodora** (Boraginaceae, with *Myrmelachista* ants), and additional **Acacia/Vachellia** species. These represent convergent evolution of ant-attracting structures (domatia, extrafloral nectaries, food bodies).

## Orchid ant-plants

### R-antadd-01
- **Subject:** taxon:Myrmecophila
- **Relationship:** HAS_TRAIT
- **Object:** trait:ant_domatia_in_orchid_pseudobulbs
- **Qualifiers:** note=epiphytic_orchids_with_domatia_in_pseudobulbs_housing_ants; ants_defend_plant_against_herbivores; convergent_with_other_myrmecophytes
- **Evidence:** observational
- **Source:** myrmecophyte orchid literature
- **Confidence:** high

### R-antadd-02
- **Subject:** taxon:Myrmecophila
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:plant-ants (Camponotus, etc.)
- **Qualifiers:** note=domatia_provide_housing; plants_provide_ants_with_housing_and_food_bodies; mutualistic_defense
- **Evidence:** observational
- **Source:** myrmecophyte literature
- **Confidence:** high

## Other domatia-bearing genera

### R-antadd-03
- **Subject:** taxon:Markea (Solanaceae)
- **Relationship:** HAS_TRAIT
- **Object:** trait:ant_domatia
- **Qualifiers:** note=Neotropical_vines_and_shrubs_with_domatia; ants_defend_against_herbivores; convergent_with_Cecropia
- **Evidence:** observational
- **Source:** myrmecophyte literature
- **Confidence:** high

### R-antadd-04
- **Subject:** taxon:Tococa (Melastomataceae)
- **Relationship:** HAS_TRAIT
- **Object:** trait:ant_domatia_and_ extrafloral_nectar
- **Qualifiers:** note=some_Tococa_species_have_domatia_or_nectar; Neotropical_shrubs; convergent_myrmecophytism
- **Evidence:** observational
- **Source:** myrmecophyte literature
- **Confidence:** medium

### R-antadd-05
- **Subject:** taxon:Cordia_alliodora
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Myrmelachista (ants)
- **Qualifiers:** note=Neotropical_tree_with_domatia_in_stem; Myrmelachista_ants_defend_against_herbivores; well-studied_myrmecophyte
- **Evidence:** observational + experimental
- **Source:** Cordia-Myrmelachista literature
- **Confidence:** high

## Acacia/Vachellia additional species

### R-antadd-06
- **Subject:** taxon:Vachellia_cornigera
- **Relationship:** INTERACTS_WITH
- **Object:** fauna:Pseudomyrmex_ants
- **Qualifiers:** note=Mesoamerican_acacia_with_domatia_and_beltian_bodies; obligate_mutualism_with_Pseudomyrmex; see `acacia_ant_mutualism.md` for_main_treatment
- **Evidence:** observational
- **Source:** acacia ant mutualism literature
- **Confidence:** high

### R-antadd-07
- **Subject:** taxon:Vachellia_nilotica
- **Relationship:** HAS_TRAIT
- **Object:** trait:extrafloral_nectar_and_domatia
- **Qualifiers:** note=African_acacia_with_ants; less_obligate_than_V._cornigera; ants_protect_against_herbivores
- **Evidence:** observational
- **Source:** African ant-plant literature
- **Confidence:** medium

## Convergent evolution

### R-antadd-08
- **Subject:** trait:domatia_and_ant_mutualism
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_evolution
- **Qualifiers:** note=domatia_evolved_independently_in_multiple_families_(Orchidaceae,_Solanaceae,_Melastomataceae,_Boraginaceae,_Fabaceae); ants_as_defenders_is_a_common_strategy
- **Evidence:** comparative
- **Source:** myrmecophyte evolution literature
- **Confidence:** high

### R-antadd-09
- **Subject:** taxon:Myrmecophila
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_epiphyte_habitats
- **Qualifiers:** note=epiphytic_orchids_in_tropical_forests; domatia_in_pseudobulbs
- **Evidence:** observational
- **Source:** orchid ecology literature
- **Confidence:** high

## Linked corpus documents

- `acacia_ant_mutualism.md` — classic Acacia mutualism
- `ant_plant_mutualisms_other_genera.md` — Cecropia/Macaranga/etc.
- `orchid_mycorrhiza.md` — orchid biology
- `04_plant_evolution/` — convergent evolution
