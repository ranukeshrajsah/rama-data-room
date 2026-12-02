---
title: Relationship Records — Excoecaria and Osbornia (Coastal Saline Trees)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: excoecaria_osbornia
document_type: dataset
evidence_type: observational
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/excoecaria_osbornia_saline_trees.md
---

# Excoecaria and Osbornia — Coastal Saline Trees Beyond Mangroves

This cluster records the relationships of **Excoecaria agallocha** (butter tree, Euphorbiaceae) and **Osbornia octodonta** (Australian coastal saline shrub, Myrtaceae) — salt-tolerant coastal trees/shrubs that are NOT mangroves but occupy similar saline coastal habitats. They illustrate that "mangrove" is an ecological guild, not a taxonomic one.

## Excoecaria — the butter tree

### R-excoecaria-01
- **Subject:** taxon:Excoecaria_agallocha
- **Relationship:** BELONGS_TO
- **Object:** taxon:Euphorbiaceae
- **Qualifiers:** rank=species; note=butter_tree; mangrove-associated_but_not_a_true_mangrove_in_strict_sense; Indo-West_Pacific
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016; mangrove literature
- **Confidence:** high

### R-excoecaria-02
- **Subject:** taxon:Excoecaria_agallocha
- **Relationship:** GROWS_IN
- **Object:** habitat:coastal_saline_estuaries_and_mangrove_margins
- **Qualifiers:** note=tolerates_salt_and_waterlogging; often_at_mangrove_landward_margins; see `mangrove_species_zonation.md`
- **Evidence:** observational
- **Source:** mangrove ecology literature
- **Confidence:** high

### R-excoecaria-03
- **Subject:** taxon:Excoecaria_agallocha
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_tolerance_and_waterlogging_tolerance
- **Qualifiers:** note=tolerates_periodic_inundation_and_saline_soil; not_as_highly_specialized_as_Rhizophora_or_Avicennia; see `halophyte_salt_exclusion.md`
- **Evidence:** observational
- **Source:** mangrove physiology literature
- **Confidence:** high

## Osbornia — Australian coastal saline shrub

### R-osbornia-01
- **Subject:** taxon:Osbornia_octodonta
- **Relationship:** BELONGS_TO
- **Object:** taxon:Myrtaceae
- **Qualifiers:** rank=species; note=Australian_coastal_saline_shrub; NOT_a_mangrove_but_salt-tolerant; family_differs_from_most_mangroves
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; Australian flora literature
- **Confidence:** high

### R-osbornia-02
- **Subject:** taxon:Osbornia_octodonta
- **Relationship:** GROWS_IN
- **Object:** habitat:coastal_saline_wetlands_southern_Australia
- **Qualifiers:** note=intertidal_and_supratidal_saline_areas; often_with_true_mangroves_(Avicennia,_Rhizophora)in_Australia
- **Evidence:** observational
- **Source:** Australian coastal ecology literature
- **Confidence:** high

## Ecological context

### R-coastal-01
- **Subject:** trait:coastal_saline_trees
- **Relationship:** HAS_TRAIT
- **Object:** trait:convergent_salt_tolerance
- **Qualifiers:** note=salt-tolerant_coastal_trees_evolved_in_multiple_unrelated_families_(Rhizophoraceae,_Myrtaceae,_Euphorbiaceae,_Combretaceae,_Lythraceae,_Arecaceae,_Malvaceae); "mangrove"is_ecological_not_taxonomic
- **Evidence:** comparative
- **Source:** mangrove evolution literature
- **Confidence:** high

### R-coastal-02
- **Subject:** taxon:Excoecaria_agallocha
- **Relationship:** THREATENED_BY
- **Object:** process:coastal_development_and_climate_change
- **Qualifiers:** threats=habitat_loss,_sea_level_rise,_cyclones; note=mangrove-associated_species_vulnerable_to_same_threats
- **Evidence:** observational
- **Source:** coastal conservation literature
- **Confidence:** high

## Linked corpus documents

- `mangrove_species_zonation.md` — mangrove genera
- `mangrove_aerial_roots.md` — mangrove adaptations
- `halophyte_saline_specialists.md` — halophytes
- `halophyte_salt_exclusion.md` — salt tolerance
