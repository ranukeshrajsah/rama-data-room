---
title: Relationship Records — Ectendomycorrhizae
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: ectendomycorrhizae
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/ectendomycorrhizae.md
---

# Ectendomycorrhizae — A Transitional Mycorrhizal Type

This cluster records the relationships of **ectendomycorrhizae** — a mycorrhizal type intermediate between ectomycorrhizae (ECM) and arbuscular mycorrhizae (AM) — characterized by a fungal sheath and intercellular hyphal penetration without arbuscules. It is found in some conifers (especially *Pinus* and *Larix*) and some broadleaf trees, and is considered a transitional or pleomorphic form on the ECM–AM continuum.

## Defining the type

### R-ectoendo-01
- **Subject:** trait:ectendomycorrhiza
- **Relationship:** HAS_TRAIT
- **Object:** trait:intermediate_mycorrhizal_form
- **Qualifiers:** mechanism=fungal_sheath_plus_intercellular_hyphal_growth_without_arbuscules; intermediate_between_ECM_and_AM; see `mycorrhiza_nutrient_uptake.md` and `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** comparative
- **Source:** mycorrhiza literature (Smith & Read)
- **Confidence:** medium
- **Notes:** The status of ectendomycorrhizae is debated — some consider it a distinct type, others a variant of ECM or AM depending on conditions.

### R-ectoendo-02
- **Subject:** taxon:Pinus (pines)
- **Relationship:** HAS_TRAIT
- **Object:** trait:ectendomycorrhizal_association
- **Qualifiers:** note=some_pine_species_show_ectendomycorrhizae_under_certain_conditions; most_pines_are_classically_ECM
- **Evidence:** observational
- **Source:** pine mycorrhiza literature
- **Confidence:** medium

### R-ectoendo-03
- **Subject:** taxon:Eucalyptus
- **Relationship:** HAS_TRAIT
- **Object:** trait:ectendomycorrhizal_or_arbutoid_association
- **Qualifiers:** note=some_Eucalyptus_species_show_ectendomycorrhizal_forms; others_are_arbutoid; see `mycorrhizal_types_ericoid_arbutoid_monotropoid.md`
- **Evidence:** observational
- **Source:** Eucalyptus mycorrhiza literature
- **Confidence:** medium

## Evolutionary significance

### R-ectoendo-04
- **Subject:** process:mycorrhizal_evolution
- **Relationship:** HAS_TRAIT
- **Object:** trait:continuum_of_mycorrhizal_types
- **Qualifiers:** note=mycorrhizal_types_exist_on_a_continuum; ectendomycorrhizae_bridge_ECM_and_AM; not_all_forms_fit_neatly_into_discrete_categories
- **Evidence:** comparative
- **Source:** mycorrhizal evolution literature
- **Confidence:** medium

### R-ectoendo-05
- **Subject:** trait:ectendomycorrhiza
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:ECM_fungi
- **Qualifiers:** note=same_fungal_groups_as_ECM_(e.g._some_Boletales,_Thelephoraceae); difference_is_in_colonization_pattern
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** medium

## Nutrient exchange

### R-ectoendo-06
- **Subject:** trait:ectendomycorrhiza
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_exchange
- **Qualifiers:** note=exchanges_carbon_for_nutrients_similar_to_other_mycorrhizal_types; exact_mechanism_less_studied_than_ECM_or_AM
- **Evidence:** observational
- **Source:** mycorrhiza literature
- **Confidence:** low
- **Notes:** Nutrient exchange mechanisms in ectendomycorrhizae are less well characterized than in ECM or AM.

## Linked corpus documents

- `mycorrhiza_nutrient_uptake.md` — core mycorrhizal types
- `mycorrhizal_types_ericoid_arbutoid_monotropoid.md` — specialized types
- `orchid_mycorrhiza.md` — orchid mycorrhiza
- `04_plant_evolution/` — symbiosis evolution
