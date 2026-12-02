---
title: Relationship Records — Legume Tripartite Symbiosis
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: legume_tripartite_symbiosis
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/legume_tripartite_symbiosis.md
---

# Legume Tripartite Symbiosis — Rhizobia + Mycorrhizae + Rhizosphere

This cluster records the relationships of **tripartite symbiosis** in legumes — the interaction of three partners: legume host, rhizobial bacteria (N₂ fixation), and arbuscular mycorrhizal fungi (P acquisition). Many legumes form both rhizobial nodules and mycorrhizal associations simultaneously, and these symbioses interact synergistically.

## The three partners

### R-trip-01
- **Subject:** taxon:legumes (Fabaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:rhizobial_bacteria
- **Qualifiers:** note=root_nodules_for_N2_fixation; see `legume_rhizobium.md`
- **Evidence:** comparative
- **Source:** legume-rhizobia literature
- **Confidence:** high

### R-trip-02
- **Subject:** taxon:legumes (Fabaceae)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:AM_fungi (arbuscular mycorrhizal fungi)
- **Qualifiers:** note=mycorrhizal_associations_for_P_acquisition; see `mycorrhiza_nutrient_uptake.md`
- **Evidence:** comparative
- **Source:** legume-mycorrhiza literature
- **Confidence:** high

### R-trip-03
- **Subject:** process:tripartite_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:synergistic_nutrient_exchange
- **Qualifiers:** note=rhizobia_provide_N,_mycorrhizae_provide_P_and_other_nutrients; together_support_legume_growth_better_than_either_alone
- **Evidence:** direct-experimental
- **Source:** tripartite symbiosis literature
- **Confidence:** high

## Interactions between symbionts

### R-trip-04
- **Subject:** process:tripartite_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:mycorrhizae_enhance_nodulation
- **Qualifiers:** note=mycorrhizal_fungi_can_enhance_rhizobial_nodulation_and_N2_fixation; phosphorus_availability_limits_nodulation
- **Evidence:** direct-experimental
- **Source:** legume symbiosis literature
- **Confidence:** high

### R-trip-05
- **Subject:** process:tripartite_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:rhizobia_may_influence_mycorrhizal_colonization
- **Qualifiers:** note=rhizobial_signaling_molecules_(e.g._lipochitooligosaccharides)_may_affect_mycorrhizal_symbiosis; shared_signaling_pathways
- **Evidence:** direct-experimental
- **Source:** symbiosis signaling literature
- **Confidence:** medium
- **Notes:** The extent of rhizobia–mycorrhizae signaling interactions is an active research area.

### R-trip-06
- **Subject:** taxon:legumes
- **Relationship:** HAS_TRAIT
- **Object:** trait:root_nodule_and_mycorrhizal_coexistence
- **Qualifiers:** note=legume_roots_can_host_both_nodules_and_mycorrhizae_simultaneously; spatial_and_temporal_partitioning_of_symbionts
- **Evidence:** observational
- **Source:** legume root biology literature
- **Confidence:** high

## Agricultural significance

### R-trip-07
- **Subject:** taxon:legumes (crop species)
- **Relationship:** USED_FOR
- **Object:** use:food_and_forage
- **Qualifiers:** evidence_level=established_agronomic; note=crops_like_soybean,_common_bean,_pea,_lentil_benefit_from_tripartite_symbiosis_for_N_and_P
- **Evidence:** observational
- **Source:** legume agronomy literature
- **Confidence:** high

### R-trip-08
- **Subject:** process:tripartite_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:inoculation_and_management
- **Qualifiers:** note=inoculation_with_rhizobia_and_mycorrhizal_fungi_can_improve_legume_yields; see `legume_rhizobium.md`
- **Evidence:** observational
- **Source:** agricultural microbiology literature
- **Confidence:** high

## Linked corpus documents

- `legume_rhizobium.md` — rhizobial symbiosis
- `mycorrhiza_nutrient_uptake.md` — mycorrhizal nutrient uptake
- `cyanobacteria_plant_symbioses.md` — cyanobacterial symbioses
- `actinorhizal_franckia_symbiosis.md` — actinorhizal symbiosis
- `14_agricultural_botany/` — legume crops
