---
title: Relationship Records — Common Mycelial Networks
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mycorrhizal_common_networks
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mycorrhizal_common_networks.md
---

# Common Mycelial Networks — Plant–Fungal–Plant Interactions

This cluster records the relationships of **common mycelial networks** (CMNs) — underground fungal networks connecting multiple plants via shared mycorrhizal hyphae — a topic of intense research and significant scientific debate. CMNs are hypothesized to facilitate carbon, nutrient, and signal transfer between plants, including from "hub" or "mother" trees to seedlings.

## The network concept

### R-cmn-01
- **Subject:** process:common_mycelial_network
- **Relationship:** PART_OF_PROCESS
- **Object:** process:mycorrhizal_symbiosis
- **Qualifiers:** mechanism=shared_mycorrhizal_fungi_connect_multiple_plant_root_systems; see `mycorrhiza_nutrient_uptake.md`
- **Evidence:** observational
- **Source:** CMN literature (Simard; Karst et al. 2023 review)
- **Confidence:** high

### R-cmn-02
- **Subject:** process:common_mycelial_network
- **Relationship:** HAS_TRAIT
- **Object:** trait:interplant_resource_transfer
- **Qualifiers:** note=carbon,_nitrogen,_and_other_resources_can_move_between_plants_via_shared_hyphae; magnitude_and_functionality_debated
- **Evidence:** comparative
- **Source:** CMN literature; see disputed_interpretation below
- **Confidence:** medium
- **Notes:** Whether CMNs provide meaningful benefits to plants under natural conditions is actively debated; some studies show significant transfer, others find negligible effects.

### R-cmn-03
- **Subject:** trait:common_mycelial_network
- **Relationship:** HAS_TRAIT
- **Object:** trait:hub_tree_function
- **Qualifiers:** note=large_old_trees_("hub"or"mother"trees)_may_export_carbon_and_nutrients_to_others; evidence_mixed
- **Evidence:** observational
- **Source:** CMN literature
- **Confidence:** low
- **Notes:** Hub tree effects are reported in some systems but their generality is contested.

## Scientific debate

### R-cmn-04
- **Subject:** process:common_mycelial_network
- **Relationship:** HAS_TRAIT
- **Object:** trait:scientific_controversy
- **Qualifiers:** note=2023_review_by_Karst_et_al._argued_CMN_functionality_is_overstated_in_popular_accounts; calls_for_more_rigorous_testing
- **Evidence:** disputed-interpretation
- **Source:** Karst, Jones & Hoeksema 2023 (New Phytologist); Simard et al. response
- **Confidence:** medium
- **Notes:** This is a genuinely contested topic; both sides have published peer-reviewed arguments.

### R-cmn-05
- **Subject:** process:common_mycelial_network
- **Relationship:** HAS_TRAIT
- **Object:** trait:experimental_difficulty
- **Qualifiers:** note=hard_to_separate_CMN_effects_from_other_factors;(isotopic_labeling,_mesh_bags,_and_other_methods_used_but_have_limitations)
- **Evidence:** comparative
- **Source:** CMN methodology literature
- **Confidence:** high

## Ecological significance

### R-cmn-06
- **Subject:** process:common_mycelial_network
- **Relationship:** HAS_TRAIT
- **Object:** trait:forest_community_implications
- **Qualifiers:** note=if_functional,_CMNs_could_influence_plant_community_composition,_succession,_and_resilience_to_disturbance
- **Evidence:** hypothesis
- **Source:** CMN ecological literature
- **Confidence:** low
- **Notes:** Community-level consequences are plausible but not well established.

### R-cmn-07
- **Subject:** process:common_mycelial_network
- **Relationship:** THREATENED_BY
- **Object:** process:soil_disturbance_and_land_use_change
- **Qualifiers:** note=plowing,_compaction,_and_deforestation_can_break_CMN_connections; restoration_may_need_to_account_for_network_recovery
- **Evidence:** observational
- **Source:** soil ecology literature
- **Confidence:** medium

## Linked corpus documents

- `mycorrhiza_nutrient_uptake.md` — mycorrhizal nutrient exchange
- `mycorrhizal_types_ericoid_arbutoid_monotropoid.md` — mycorrhizal types
- `ectendomycorrhizae.md` — intermediate mycorrhizal form
- `10_plant_ecology/` — forest ecology
