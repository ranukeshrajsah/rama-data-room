---
title: Relationship Records — Apomixis and Seedless Reproduction
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: apomixis_seedless_reproduction
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/apomixis_seedless_reproduction.md
---

# Apomixis and Seedless Reproduction in Plants

This cluster records the relationships of **apomixis** — asexual reproduction through seeds without fertilization — and related seedless/vegetative reproductive strategies. Apomixis produces genetically identical offspring (clones) via seeds and is found in ~2–5% of flowering plants, including many weeds, some crops, and several tropical trees.

## Mechanisms of apomixis

### R-apomixis-01
- **Subject:** process:apomixis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:reproduction
- **Qualifiers:** mechanism=embryo_develops_from_unfertilized_egg_cell_(parthenogenesis)_or_from_maternal_tissue_(apospory,_apogamy); offspring_are_genetically_identical_to_mother
- **Evidence:** comparative
- **Source:** apomixis literature (Bashaw & Hanna; Nogler)
- **Confidence:** high

### R-apomixis-02
- **Subject:** process:apomixis
- **Relationship:** HAS_TRAIT
- **Object:** trait:genetic_clonality
- **Qualifiers:** note=apomictic_offspring_are_clones_of_mother; advantageous_in_stable_environments; disadvantageous_in_changing_environments
- **Evidence:** comparative
- **Source:** apomixis evolution literature
- **Confidence:** high

### R-apomixis-03
- **Subject:** process:apomixis
- **Relationship:** HAS_TRAIT
- **Object:** trait:pseudogamy_vs_autonomous_apomixis
- **Qualifiers:** note=pseudogamy=embryo_develops_without_fertilization_but_pollen_still_needed_for_endosperm; autonomous_apomixis=no_pollen_needed; see `coevolution_pollinator_syndrome.md` for_pseudogamy_context
- **Evidence:** comparative
- **Source:** apomixis biology literature
- **Confidence:** high

## Apomictic taxa

### R-apomixis-04
- **Subject:** taxon:Taraxacum (dandelions)
- **Relationship:** HAS_TRAIT
- **Object:** trait:apomictic_seed_production
- **Qualifiers:** note=many_dandelions_are_apomictic_triploids_producing_seeds_without_fertilization; see `wind_dispersal_dandelion.md`
- **Evidence:** comparative
- **Source:** dandelion biology literature
- **Confidence:** high

### R-apomixis-05
- **Subject:** taxon:Rubus (blackberries, raspberries)
- **Relationship:** HAS_TRAIT
- **Object:** trait:apomictic_seed_production
- **Qualifiers:** note=many_Rubus_species_are_apomictic_polyploids; agamospermy_common_in_the_genus
- **Evidence:** comparative
- **Source:** Rubus biology literature
- **Confidence:** high

### R-apomixis-06
- **Subject:** taxon:Pennisetum and other tropical grasses
- **Relationship:** HAS_TRAIT
- **Object:** trait:facultative_or_obligate_apomixis
- **Qualifiers:** note=some_grasses_have_facultative_apomixis_(e.g._some_Pennisetum); apomixis_is_a_target_for_crop_improvement
- **Evidence:** comparative
- **Source:** grass reproduction literature
- **Confidence:** medium

### R-apomixis-07
- **Subject:** taxon:Citrus and other tropical trees
- **Relationship:** HAS_TRAIT
- **Object:** trait:nucellar_embryony
- **Qualifiers:** note=some_tropical_trees_produce_embryos_from_nucellar_tissue_(not_true_apomixis_but_similar_effect); polyembryony_common_in_citrus
- **Evidence:** comparative
- **Source:** tropical tree reproduction literature
- **Confidence:** medium
- **Notes:** Nucellar embryony is distinct from apomixis but produces clonal embryos; important for citrus rootstocks.

## Agricultural significance

### R-apomixis-08
- **Subject:** process:apomixis
- **Relationship:** HAS_TRAIT
- **Object:** trait:crop_improvement_potential
- **Qualifiers:** note=apomixis_could_lock_in_heterosis_in_F1_hybrids_for_clonal_seed_production; major_goal_of_apomixis_research
- **Evidence:** comparative
- **Source:** apomixis research literature
- **Confidence:** high

### R-apomixis-09
- **Subject:** process:apomixis
- **Relationship:** GROWS_IN
- **Object:** habitat:weedy_and_disturbed_habitats
- **Qualifiers:** note=apomictic_lineages_are_common_in_weeds_(Taraxacum,_Rubus,_Hieracium); clonality_aids_colonization
- **Evidence:** observational
- **Source:** weed biology literature
- **Confidence:** high

## Linked corpus documents

- `domestication_banana_plantain.md` — clonal crop propagation
- `wind_dispersal_dandelion.md` — dandelion biology
- `coevolution_pollinator_syndrome.md` — pseudogamy context
- `04_plant_evolution/` — asexual reproduction evolution
- `14_agricultural_botany/` — crop reproduction
