---
title: Relationship Records — Thesium, Osyris, and Exocarpos (Santalaceae Hemiparasites)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_thesium_osyris_exocarpos
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_thesium_osyris_exocarpos.md
---

# Thesium, Osyris, and Exocarpos — Santalaceae Hemiparasites

This cluster records the relationships of **hemiparasitic members of Santalaceae** — *Thesium* (European/Balkan hemiparasites), *Osyris* (European/Mediterranean), and *Exocarpos* (Australian "native peach"). These are photosynthetic root hemiparasites that are less reduced than holoparasites like *Rafflesia*, retaining green shoots and leaves while extracting water and nutrients from host roots.

## Thesium — European/Balkan hemiparasites

### R-thesium-01
- **Subject:** taxon:Thesium
- **Relationship:** BELONGS_TO
- **Object:** taxon:Santalaceae
- **Qualifiers:** rank=genus; approx_species=200+; herbaceous_or_shrubby_hemiparasites_of_Europe_and_Asia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016
- **Confidence:** high

### R-thesium-02
- **Subject:** taxon:Thesium_linophyllon (and relatives)
- **Relationship:** PARASITIZES
- **Object:** taxon:grass_and_herb_roots
- **Qualifiers:** note=root_hemiparasite; parasitizes_grasses_and_forbs; see `mistletoe_parasitism.md` for_hemiparasitism
- **Evidence:** observational
- **Source:** Thesium ecology literature
- **Confidence:** medium

## Osyris — Mediterranean hemiparasites

### R-osyris-01
- **Subject:** taxon:Osyris
- **Relationship:** BELONGS_TO
- **Object:** taxon:Santalaceae
- **Qualifiers:** rank=genus; approx_species=10-15; shrubs_of_Mediterranean_and_macaronesia
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-osyris-02
- **Subject:** taxon:Osyris_alba (sarcocele)
- **Relationship:** PARASITIZES
- **Object:** taxon:shrub_and_tree_roots
- **Qualifiers:** note=hemiparasitic_shrub; parasitizes_roots_of_other_shrubs_and_trees; retains_photosynthetic_leaves
- **Evidence:** observational
- **Source:** Osyris biology literature
- **Confidence:** medium

## Exocarpos — Australian hemiparasites

### R-exocarpos-01
- **Subject:** taxon:Exocarpos
- **Relationship:** BELONGS_TO
- **Object:** taxon:Santalaceae
- **Qualifiers:** rank=genus; approx_species=10-15; Australian_hemiparasitic_shrubs_and_trees
- **Evidence:** taxonomic-interpretation
- **Source:** POWO
- **Confidence:** high

### R-exocarpos-02
- **Subject:** taxon:Exocarpos_cupressiformis (native peach)
- **Relationship:** PARASITIZES
- **Object:** taxon:Eucalyptus_and_other_host_roots
- **Qualifiers:** note=hemiparasitic_shrub; parasitizes_roots_of_eucalypts_and_other_trees; retains_photosynthesis
- **Evidence:** observational
- **Source:** Australian ecology literature
- **Confidence:** medium

## Santalaceae hemiparasitism pattern

### R-santal-01
- **Subject:** taxon:Santalaceae (hemiparasitic members)
- **Relationship:** HAS_TRAIT
- **Object:** trait:root_hemiparasitism_with_photosynthesis
- **Qualifiers:** note=Santalaceae_contains_both_parasitic_and_non-parasitic_species; hemiparasites_retain_leaves_and_photosynthesize_but_extract_water_and_some_nutrients_from_hosts
- **Evidence:** comparative
- **Source:** Santalaceae biology literature; `mistletoe_parasitism.md`
- **Confidence:** high

### R-santal-02
- **Subject:** taxon:Santalum_album (sandalwood)
- **Relationship:** PARASITIZES
- **Object:** taxon:host_plant_roots
- **Qualifiers:** note=hemiparasitic_tree; obtains_water_and_minerals_from_hosts_but_photosynthesizes; valuable_for_sandalwood_oil
- **Evidence:** observational
- **Source:** sandalwood literature; `mistletoe_parasitism.md`
- **Confidence:** high

## Linked corpus documents

- `mistletoe_parasitism.md` — hemiparasitic biology
- `parasitic_hemiparasitic_mistletoes.md` — other hemiparasites
- `parasitic_orebanche_striga.md` — holoparasitic root parasites
- `04_plant_evolution/` — parasitism evolution
