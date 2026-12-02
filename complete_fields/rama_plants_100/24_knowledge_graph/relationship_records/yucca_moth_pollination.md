---
title: Relationship Records — Yucca–Yucca Moth Pollination Mutualism
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: yucca_moth_pollination
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/yucca_moth_pollination.md
---

# The Yucca–Yucca Moth Obligate Mutualism

This cluster records the relationships of the yucca–yucca moth mutualism (Agavaceae/Asparagaceae, genus *Yucca* and *Hesperoyucca*; Prodoxidae moths, genus *Tegeticula* and *Parategeticula*). The interaction is obligate in both directions: yuccas depend on the moths for pollination, and the moths depend on yucca seeds as larval food. It is a classic example of coevolved species specificity.

## Taxonomic placement and partners

### R-yucca-01
- **Subject:** taxon:Yucca
- **Relationship:** BELONGS_TO
- **Object:** family:Asparagaceae (APG IV; formerly Agavaceae in older treatments)
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Asparagaceae in Asparagales)
- **Confidence:** high
- **Notes:** Family placement changed between classifications; APG IV places *Yucca* in Asparagaceae subfamily Agavoideae.

### R-yucca-02
- **Subject:** taxon:Yucca (and Hesperoyucca)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** fauna:Tegeticula_and_Parategeticula_moths (Prodoxidae)
- **Qualifiers:** interaction_type=mutualism_with_cheating_variants; specificity=high_but_with_punctuated_coevolution
- **Evidence:** direct-experimental + observational
- **Source:** yucca moth literature (Pellmyr, Sword, etc.)
- **Confidence:** high

## Pollination mechanism

### R-yucca-03
- **Subject:** fauna:Tegeticula_moths
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:active_pollination
- **Qualifiers:** mechanism=female_collects_pollen_into_specialized_organs_then_places_it_on_stigma
- **Evidence:** direct-experimental
- **Source:** yucca moth behavior literature
- **Confidence:** high

### R-yucca-04
- **Subject:** taxon:Yucca
- **Relationship:** POLLINATED_BY
- **Object:** fauna:Tegeticula_and_Parategeticula_moths
- **Qualifiers:** specificity=each_yucca_species_primarily_associated_with_one_or_few_moth_species
- **Evidence:** observational + experimental
- **Source:** coevolution literature
- **Confidence:** high

### R-yucca-05
- **Subject:** fauna:Tegeticula_moths
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:oviposition_into_yucca_ovary
- **Qualifiers:** timing=after_pollination; eggs_deposited_directly_into_flower_ovary
- **Evidence:** direct-experimental
- **Source:** yucca moth biology literature
- **Confidence:** high

### R-yucca-06
- **Subject:** taxon:Yucca
- **Relationship:** HAS_TRAIT
- **Object:** trait:moth_pollination_dependence
- **Qualifiers:** consequence=no_moth_no_seed_set (obligate); flowers_produce_no_attractive_reward_other_than_pollination_service
- **Evidence:** direct-experimental (exclusion experiments)
- **Source:** yucca ecology literature
- **Confidence:** high

### R-yucca-07
- **Subject:** taxon:Yucca fruit/seeds
- **Relationship:** PROVIDES_FOOD_FOR
- **Object:** fauna:Tegeticula_larvae
- **Qualifiers:** resource=developing_seeds; larvae_consume_subset_of_seeds
- **Evidence:** direct-experimental
- **Source:** yucca moth literature
- **Confidence:** high

## Cheating and coevolutionary dynamics

### R-yucca-08
- **Subject:** fauna:some_Prodoxidae (e.g., *Prodoxus*, some Tegeticula)
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:Yucca
- **Qualifiers:** interaction_type=cheating_or_commensal_parasitism (oviposit_without_pollinating)
- **Evidence:** observational
- **Source:** cheater literature (Pellmyr et al.)
- **Confidence:** high
- **Notes:** The mutualism is leaky — "cheater" moths that oviposit without pollinating impose selection on hosts; coevolutionary arms race documented.

### R-yucca-09
- **Subject:** taxon:Yucca
- **Relationship:** HAS_TRAIT
- **Object:** trait:floral_traits_matching_moth_morphology
- **Qualifiers:** traits=corolla_shape, scent chemistry, timing; matching=species_specific
- **Evidence:** comparative
- **Source:** pollination biology literature
- **Confidence:** medium

## Applied and ecological context

### R-yucca-10
- **Subject:** taxon:Yucca
- **Relationship:** USED_FOR
- **Object:** use:fiber (sisal from *Y. filamentosa* and relatives; also *Agave*)
- **Qualifiers:** evidence_level=established_agronomic; note=fibers_from_leaves
- **Evidence:** observational
- **Source:** fiber crop literature; `crop_species_catalogue.md`
- **Confidence:** high

### R-yucca-11
- **Subject:** taxon:Yucca
- **Relationship:** USED_FOR
- **Object:** use:ornamental (desert landscaping, "yucca moth" gardens)
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** observational
- **Source:** horticulture literature
- **Confidence:** high

### R-yucca-12
- **Subject:** taxon:Yucca
- **Relationship:** GROWS_IN
- **Object:** habitat:arid_and_semiarid_deserts_and_grasslands (North and Central America)
- **Qualifiers:** range=western_North_America_and_Mesoamerica
- **Evidence:** observational
- **Source:** POWO distribution
- **Confidence:** high

## Linked corpus documents

- `04_plant_evolution/` — coevolution, obligate mutualism
- `10_plant_ecology/` — mutualism theory, cheating
- `09_plant_development_and_reproduction/` — pollination biology
- `yucca_moth_pollination` relates to `fig_wasp_pollination.md` and `coevolution_pollinator_syndrome.md` in this folder
