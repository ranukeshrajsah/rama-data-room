---
title: Relationship Records — Euphrasia and Pedicularis (Hemiparasitic Herbs)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_euphrasia_pedicularis
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_euphrasia_pedicularis.md
---

# Euphrasia and Pedicularis — Hemiparasitic European Herbs

This cluster records the relationships of **Euphrasia** (eyebright, Orobanchaceae) and **Pedicularis** (lousewort, Orobanchaceae) — herbaceous hemiparasites common in European meadows, heaths, and alpine zones. Both are photosynthetic root hemiparasites that attach to neighboring plant roots via haustoria, and both have complex taxonomies with many microspecies.

## Taxonomic placement

### R-euph-01
- **Subject:** taxon:Euphrasia
- **Relationship:** BELONGS_TO
- **Object:** taxon:Orobanchaceae
- **Qualifiers:** rank=genus; approx_species=100-200+; herbaceous_hemiparasites_of_Europe_and_Asia; see `parasitic_orebanche_striga.md`
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-euph-02
- **Subject:** taxon:Pedicularis
- **Relationship:** BELONGS_TO
- **Object:** taxon:Orobanchaceae
- **Qualifiers:** rank=genus; approx_species=300-600; herbaceous_hemiparasites_of_northern_temperate_and_alpine_regions
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-euph-03
- **Subject:** taxon:Orobanchaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:hemiparasitism_spectrum
- **Qualifiers:** note=family_contains_holoparasites_(Orobanche,_Striga),_hemiparasites_(Euphrasia,_Pedicularis,_Rhinanthus),_and_non-parasitic_relatives; parasitism_evolved_multiple_times
- **Evidence:** comparative
- **Source:** Orobanchaceae evolution literature
- **Confidence:** high

## Hemiparasitic biology

### R-euph-04
- **Subject:** taxon:Euphrasia
- **Relationship:** PARASITIZES
- **Object:** taxon:grass_and_herb_roots
- **Qualifiers:** note=root_hemiparasite; attaches_to_roots_of_neighboring_plants; retains_photosynthesis_but_extracts_water_and_nutrients
- **Evidence:** observational
- **Source:** hemiparasite ecology literature
- **Confidence:** high

### R-euph-05
- **Subject:** taxon:Pedicularis
- **Relationship:** PARASITIZES
- **Object:** taxon:diverse_host_roots
- **Qualifiers:** note=root_hemiparasite; broad_host_range; alpine_and_meadow_species_common
- **Evidence:** observational
- **Source:** hemiparasite ecology literature
- **Confidence:** high

### R-euph-06
- **Subject:** taxon:Euphrasia and Pedicularis
- **Relationship:** HAS_TRAIT
- **Object:** trait:haustorial_attachment
- **Qualifiers:** note=haustoria_penetrate_host_roots_to_extract_xylem_phloem_or_both; see `parasitic_haustorium_evolution.md`,_`mistletoe_parasitism.md`
- **Evidence:** comparative
- **Source:** parasitic plant morphology literature
- **Confidence:** high

## Taxonomic complexity and uses

### R-euph-07
- **Subject:** taxon:Euphrasia and Pedicularis
- **Relationship:** HAS_TRAIT
- **Object:** trait:species_complexes_and_microspecies
- **Qualifiers:** note=both_genera_have_many_microspecies_with_subtle_morphological_differences; taxonomy_contested; hybridization_common
- **Evidence:** taxonomic-interpretation
- **Source:** taxonomic literature
- **Confidence:** medium
- **Notes:** Euphrasia and Pedicularis are notorious for difficult species delimitation; many "species" may be apomictic lineages.

### R-euph-08
- **Subject:** taxon:Euphrasia (eyebright)
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine
- **Qualifiers:** evidence_level=traditional_use; note=historically_used_for_eye_conditions; clinical_evidence_limited_and_mixed
- **Evidence:** traditional-knowledge
- **Source:** ethnobotany literature
- **Confidence:** medium
- **Notes:** Eyebright's traditional use is well documented; modern clinical evidence for efficacy is weak/inconsistent.

### R-euph-09
- **Subject:** taxon:Pedicularis
- **Relationship:** GROWS_IN
- **Object:** habitat:meadows_heaths_and_alpine_zones
- **Qualifiers:** note=common_in_European_meadows,_heaths,_and_alpine_flora; Pedicularis_is_diverse_in_Himalayas
- **Evidence:** observational
- **Source:** plant geography literature
- **Confidence:** high

## Linked corpus documents

- `parasitic_orebanche_striga.md` — Orobanchaceae holoparasites
- `parasitic_haustorium_evolution.md` — haustorium evolution
- `mistletoe_parasitism.md` — hemiparasitism general
- `alpine_cushion_and_rock_plants.md` — alpine habitat
