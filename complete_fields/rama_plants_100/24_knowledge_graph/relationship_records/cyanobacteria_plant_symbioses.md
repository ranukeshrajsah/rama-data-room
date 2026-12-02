---
title: Relationship Records — Cyanobacteria–Plant Symbioses
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: cyanobacteria_plant_symbioses
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/cyanobacteria_plant_symbioses.md
---

# Cyanobacteria–Plant Symbioses — Nitrogen Fixation Beyond Rhizobia

This cluster records the relationships of plants that form symbioses with **cyanobacteria** (Nostoc, Anabaena, Calothrix, etc.) for biological nitrogen fixation — including cycads, *Gunnera*, *Azolla*, liverworts, and hornworts. These are independent origins of cyanobacterial symbiosis, distinct from the rhizobial (legume) and actinorhizal (Frankia) symbioses.

## The cyanobacterial symbiosis

### R-cyano-01
- **Subject:** process:cyanobacterial_symbiosis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** note=cyanobacteria_fix_atmospheric_N2_in_specialized_cells_(heterocysts); see `legume_rhizobium.md` for_other_N2_fixing_symbioses
- **Evidence:** comparative
- **Source:** cyanobacteria symbiosis literature
- **Confidence:** high

### R-cyano-02
- **Subject:** microbe:Nostoc and related cyanobacteria
- **Relationship:** HAS_TRAIT
- **Object:** trait:heterocyst_differentiation
- **Qualifiers:** note=heterocysts_are_specialized_cells_where_N2_fixation_occurs; oxygen_protected_environment
- **Evidence:** comparative
- **Source:** cyanobacteria biology literature
- **Confidence:** high

## Key plant partners

### R-cyano-03
- **Subject:** taxon:cycads (Cycadophyta)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Nostoc cyanobacteria
- **Qualifiers:** note=coralloid_roots_house_cyanobacteria; cycads_are_ancient_gymnosperms_with_obligate_or_facultative_cyanobacterial_symbiosis
- **Evidence:** observational
- **Source:** cycad biology literature
- **Confidence:** high

### R-cyano-04
- **Subject:** taxon:Gunnera
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Nostoc cyanobacteria
- **Qualifiers:** note=tropical_herb_with_stem_glands_housing_cyanobacteria; important_N_source_in_pioneer_habitats
- **Evidence:** observational
- **Source:** Gunnera symbiosis literature
- **Confidence:** high

### R-cyano-05
- **Subject:** taxon:Azolla (water fern)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Anabaena cyanobacteria
- **Qualifiers:** note=free-floating_aquatic_fern_with_leaf_cavities_housing_Anabaena; important_in_rice_paddy_N_cycling; see `legume_rhizobium.md`
- **Evidence:** observational
- **Source:** Azolla symbiosis literature
- **Confidence:** high

### R-cyano-06
- **Subject:** taxon:liverworts_and_hornworts (Bryophyta)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Nostoc cyanobacteria
- **Qualifiers:** note=some_mosses,_liverworts,_and_hornworts_have_cyanobacterial_symbioses; ancestral_in_plant_evolution
- **Evidence:** comparative
- **Source:** bryophyte symbiosis literature
- **Confidence:** high

## Evolutionary significance

### R-cyano-07
- **Subject:** process:cyanobacterial_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:independent_origins
- **Qualifiers:** note=cyanobacterial_symbioses_evolved_multiple_times_independently_in_different_plant_lineages; distinct_from_rhizobial_and_actinorhizal_symbioses
- **Evidence:** comparative + phylogenomic
- **Source:** symbiosis evolution literature
- **Confidence:** high

### R-cyano-08
- **Subject:** process:cyanobacterial_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:ancient_origin
- **Qualifiers:** note=cyanobacteria_are_endosymbiotic_ancestors_of_chloroplasts_(see `chloroplast_endosymbiosis.md`); their_symbioses_with_plants_are_evolutionarily_old
- **Evidence:** comparative
- **Source:** endosymbiosis literature
- **Confidence:** high

## Ecological significance

### R-cyano-09
- **Subject:** process:cyanobacterial_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:pioneer_species_nitrogen_input
- **Qualifiers:** note=cyanobacterial_symbiosis_is_common_in_pioneer_plants_colonizing_N-poor_substrates; Gunnera_in_volcanic_soils,_Azolla_in_flooded_rice_fields
- **Evidence:** observational
- **Source:** ecological literature
- **Confidence:** high

## Linked corpus documents

- `legume_rhizobium.md` — rhizobial symbiosis
- `actinorhizal_franckia_symbiosis.md` — actinorhizal symbiosis
- `chloroplast_endosymbiosis.md` — endosymbiosis
- `04_plant_evolution/` — symbiosis evolution
