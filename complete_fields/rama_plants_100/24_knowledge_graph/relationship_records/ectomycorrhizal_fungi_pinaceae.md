---
title: Relationship Records — Ectomycorrhizal Fungi and Pinaceae
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: ectomycorrhizal_fungi_pinaceae
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/ectomycorrhizal_fungi_pinaceae.md
---

# Ectomycorrhizal Fungi and Pinaceae — Forest Dominance

This cluster records the relationships of **ectomycorrhizal (ECM) fungi** with Pinaceae (pines, spruces, firs) — the most ecologically and economically important ECM association in Northern Hemisphere forests. ECM fungi envelop pine roots, form the forest floor "mats" (e.g., Piloderma, Rhizopogon), produce truffles and other edible fungi, and mediate carbon and nutrient cycling in boreal and temperate forests.

## The ECM association with pines

### R-ecm-01
- **Subject:** taxon:Pinaceae
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:ECM_fungi
- **Qualifiers:** note=nearly_all_pinaceae_form_ECM_associations; see `mycorrhiza_nutrient_uptake.md` for_general_ECM_biology
- **Evidence:** comparative
- **Source:** ECM literature (Smith & Read; Tedersoo et al.)
- **Confidence:** high

### R-ecm-02
- **Subject:** taxon:Pinus
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:ECM_fungi (Suillus, Rhizopogon, Piloderma, etc.)
- **Qualifiers:** note=genus-specific_associations_common; Suillus_and_Rhizopogon_are_pin-associated_genera
- **Evidence:** observational
- **Source:** pine mycorrhiza literature
- **Confidence:** high

### R-ecm-03
- **Subject:** trait:ECM_fungi
- **Relationship:** HAS_TRAIT
- **Object:** trait:host_specificity_and_generalism
- **Qualifiers:** note=some_ECM_fungi_are_host-specific_(e.g._Suillus_with_pinus); others_are_generalists; see `mycorrhiza_nutrient_uptake.md`
- **Evidence:** comparative
- **Source:** ECM specificity literature
- **Confidence:** high

## Ecological and economic significance

### R-ecm-04
- **Subject:** trait:ECM_fungi
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_exchange
- **Qualifiers:** note=ECM_fungi_exchange_carbon_for_nutrients_(N,_P,_water); expand_root_effective_area; see `mycorrhiza_nutrient_uptake.md`
- **Evidence:** comparative
- **Source:** ECM physiology literature
- **Confidence:** high

### R-ecm-05
- **Subject:** trait:ECM_fungi
- **Relationship:** PRODUCES
- **Object:** product:mushrooms_and_truffles
- **Qualifiers:** note=many_ECM_fungi_produce_edible_mushrooms_(e.g._Boletus,Cantharellus,Tricholoma)_and_truffles_(Tuber_spp.); important_foraging_and_agricultural_crops
- **Evidence:** observational
- **Source:** mycology literature
- **Confidence:** high

### R-ecm-06
- **Subject:** trait:ECM_fungi
- **Relationship:** DOMINATES
- **Object:** habitat:boreal_and_temperate_forests
- **Qualifiers:** note=ECM_associations_dominate_boreal_and_temperate_forest_floor; form_extensive_mycelial_networks; see `mycorrhizal_common_networks.md`
- **Evidence:** observational
- **Source:** forest ecology literature
- **Confidence:** high

## Fungal diversity

### R-ecm-07
- **Subject:** taxon:Pinaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:high_ECM_fungal_diversity
- **Qualifiers:** note=pin_associated_ECM_fungi_include_thousands_of_species_across_Basidiomycota_and_Ascomycota; see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** observational
- **Source:** ECM diversity literature
- **Confidence:** high

### R-ecm-08
- **Subject:** trait:ECM_fungi
- **Relationship:** THREATENED_BY
- **Object:** process:forest_disturbance_and_climate_change
- **Qualifiers:** threats=fire,_drought,_pests_(e.g._bark_beetles),_climate_change; note=ECM_fungi_can_be_disrupted_by_disturbance
- **Evidence:** observational
- **Source:** forest ecology literature
- **Confidence:** high

## Linked corpus documents

- `mycorrhiza_nutrient_uptake.md` — ECM biology
- `mycorrhizal_common_networks.md` — mycelial networks
- `ectendomycorrhizae.md` — intermediate mycorrhizal form
- `sequoia_wood_density.md` — conifer forest
- `serotinous_cones_fire.md` — fire ecology
