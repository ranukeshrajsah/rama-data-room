---
title: Relationship Records — Acacia–Ant Mutualism
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: acacia_ant_mutualism
biological_scale: organismal
document_type: dataset
evidence_type: observational
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/acacia_ant_mutualism.md
---

# The Acacia–Ant Defensive Mutualism

This cluster records the relationships of the acacia–ant (Fabaceae, genus *Acacia* sensu lato / now split across *Vachellia*, *Senegalia*, and *Acacia* s.s. under APG IV-aligned treatments; ants, primarily Formicinae and Myrmicinae) mutualism. Ant-plants (*Myrmecophytes*) are among the best-known examples of defensive mutualism; the relationship involves food rewards (extrafloral nectar, Beltian bodies) exchanged for herbivore defense and sometimes pruning of competing vegetation.

## Taxonomic placement

### R-acacia-01
- **Subject:** taxon:Acacia sensu lato (myrmecophytic species)
- **Relationship:** BELONGS_TO
- **Object:** family:Fabaceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; LPWG 2017 (note: genus split into Vachellia, Senegalia, Acacia s.s.)
- **Confidence:** high
- **Notes:** The broad genus "Acacia" was split; myrmecophytes occur in *Vachellia* (e.g., *V. collinsii*, *V. hindsii*) and *Senegalia*.

### R-acacia-02
- **Subject:** taxon:myrmecophytic_acacias (e.g., *Vachellia collinsii*, *V. hindsii*, *V. cornigera*)
- **Relationship:** HAS_TRAIT
- **Object:** trait:domatia (swollen thorns or stipular spines housing ant colonies)
- **Qualifiers:** structure=modified_thorns_or_stipules; function=ant_nest_sites
- **Evidence:** observational
- **Source:** ant-plant literature (Janzen 1966 classic; subsequent work)
- **Confidence:** high

### R-acacia-03
- **Subject:** taxon:myrmecophytic_acacias
- **Relationship:** PRODUCES
- **Object:** product:extrafloral_nectar_and_Beltian_bodies
- **Qualifiers:** rewards=carbohydrate-rich_nectar_on_leaf_stalks + protein/lipid-rich_Beltian_bodies_on_leaflets
- **Evidence:** direct-experimental (chemical analysis)
- **Source:** ant-plant reward literature
- **Confidence:** high

## Mutualism dynamics

### R-acacia-04
- **Subject:** fauna:resident_ants (e.g., *Pseudomyrmex* in New World acacias)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:patrolling_and_herbivore_defense
- **Qualifiers:** behavior=constant_patrols; response=attack_herbivores_and_competing_vines
- **Evidence:** direct-experimental (exclusion experiments, Janzen-style)
- **Source:** ant defense literature
- **Confidence:** high

### R-acacia-05
- **Subject:** fauna:resident_ants
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:pruning_competing_vegetation
- **Qualifiers:** behavior=cut_and_drop_competing_plant_material; context=light_competition_around_crown
- **Evidence:** direct-experimental
- **Source:** ant-plant literature
- **Confidence:** high

### R-acacia-06
- **Subject:** taxon:myrmecophytic_acacias
- **Relationship:** SYMBIOTIC_WITH
- **Object:** fauna:resident_ants
- **Qualifiers:** mutualism=food_for_protection; fitness_benefit=host_suffers_less_herbivory
- **Evidence:** direct-experimental (ant exclusion experiments)
- **Source:** classic ant-plant studies
- **Confidence:** high

### R-acacia-07
- **Subject:** taxon:myrmecophytic_acacias
- **Relationship:** HAS_TRAIT
- **Object:** trait:constitutive_extrafloral_nectar
- **Qualifiers:** note=EFN_production_unrelated_to_flowering; serves_ant_mutualists
- **Evidence:** observational
- **Source:** EFN literature; corpus `12_plant_biochemistry`
- **Confidence:** high

### R-acacia-08
- **Subject:** fauna:non_resident_ants
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:myrmecophytic_acacias (EFN sources)
- **Qualifiers:** interaction_type=commensal_or_parasitic_nectar_thieves; context=non-defending_ants_exploit_nectar
- **Evidence:** observational
- **Source:** ant-plant literature
- **Confidence:** medium

## Comparative and applied context

### R-acacia-09
- **Subject:** trait:domatia-based_ant_mutualism
- **Relationship:** INTERACTS_WITH
- **Object:** other_myrmecophyte_lineages (e.g., *Cecropia*, *Macaranga* in Malvaceae)
- **Qualifiers:** note=convergent_evolution_of_domatia_and_ant_rewards_across_unrelated_plant_families
- **Evidence:** comparative
- **Source:** ant-plant comparative literature
- **Confidence:** high

### R-acacia-10
- **Subject:** taxon:Acacia/Vachellia/Senegalia
- **Relationship:** USED_FOR
- **Object:** use:multiple (gums, tannins, fodder, timber, N_fixation)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** tropical agroforestry literature
- **Confidence:** high

### R-acacia-11
- **Subject:** taxon:Acacia senegal (gum arabic source)
- **Relationship:** PRODUCES
- **Object:** product:gum_arabic
- **Qualifiers:** use=food_additive_emulsifier_pharma_excipient; source_bark_wounding
- **Evidence:** observational
- **Source:** gum arabic literature; `16_ethnobotany/`
- **Confidence:** high

### R-acacia-12
- **Subject:** taxon:myrmecophytic_acacias
- **Relationship:** GROWS_IN
- **Object:** habitat:tropical_and_subtropical_dry_forests_savannas
- **Evidence:** observational
- **Source:** POWO distribution
- **Confidence:** high

### R-acacia-13
- **Subject:** taxon:Acacia (Fabaceae)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:rhizobial_bacteria
- **Qualifiers:** note=like_most_legumes_fixes_N2_in_nodules; distinct_from_ant_mutualism
- **Evidence:** direct-experimental
- **Source:** legume-rhizobium literature; `legume_rhizobium.md`
- **Confidence:** high

## Linked corpus documents

- `10_plant_ecology/` — mutualism, defense mutualisms
- `12_plant_biochemistry/` — extrafloral nectar, secondary metabolites
- `16_ethnobotany/` — gum arabic, traditional uses
- `14_agricultural_botany/` — agroforestry acacias
- `04_plant_evolution/` — convergent evolution of myrmecophytism
