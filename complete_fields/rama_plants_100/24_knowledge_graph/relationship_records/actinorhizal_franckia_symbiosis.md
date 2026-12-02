---
title: Relationship Records — Actinorhizal Symbiosis (Frankia)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: actinorhizal_franckia
document_type: dataset
evidence_type: comparative
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/actinorhizal_franckia_symbiosis.md
---

# Actinorhizal Symbiosis — Frankia and Non-Legume N₂ Fixers

This cluster records the relationships of **actinorhizal plants** — non-legume plants that form root nodule symbioses with the actinobacterium *Frankia* for biological nitrogen fixation. Includes *Alnus* (alders), *Casuarina* (she-oaks), *Elaeagnus* (oleasters), *Myrica* (bayberries), and relatives — important pioneer species in N-poor soils.

## The Frankia symbiosion

### R-frankia-01
- **Subject:** taxon:Frankia
- **Relationship:** HAS_TRAIT
- **Object:** trait:actinorhizal_nitrogen_fixation
- **Qualifiers:** note=Frankia_is_an_actinobacterium_(filamentous_bacterium); forms_root_nodules_and_fixes_N2; see `legume_rhizobium.md` for_rhizobial_comparison
- **Evidence:** comparative
- **Source:** actinorhizal symbiosis literature
- **Confidence:** high

### R-frankia-02
- **Subject:** microbe:Frankia
- **Relationship:** HAS_TRAIT
- **Object:** trait:vesicle_and_sporangia_differentiation
- **Qualifiers:** note=Frankia_forms_vesicles_(N2-fixing_cells)_and_sporangia_in_nodules; similar_to_heterocysts_in_cyanobacteria_but_different_structure
- **Evidence:** comparative
- **Source:** Frankia biology literature
- **Confidence:** high

### R-frankia-03
- **Subject:** process:actinorhizal_symbiosis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** note=actinorhizal_symbiosis_is_independent_origin_of_N2_fixation_from_legume-rhizobia_symbiosis; see `cyanobacteria_plant_symbioses.md`
- **Evidence:** comparative
- **Source:** symbiosis evolution literature
- **Confidence:** high

## Key actinorhizal plants

### R-frankia-04
- **Subject:** taxon:Alnus (alders)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Frankia
- **Qualifiers:** note=Betulaceae; widespread_in_Northern_Hemisphere; important_pioneer_species; see `oak_forest_ecosystem.md` for_oak_comparison
- **Evidence:** observational
- **Source:** alder ecology literature
- **Confidence:** high

### R-frankia-05
- **Subject:** taxon:Casuarina and Allocasuarina (she-oaks)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Frankia
- **Qualifiers:** note=Casuarinaceae; important_in_tropical_and_subtropical_reforestation; see `halophyte_irrigated_agriculture.md` for_saline_agriculture_context
- **Evidence:** observational
- **Source:** Casuarina ecology literature
- **Confidence:** high

### R-frankia-06
- **Subject:** taxon:Elaeagnus (oleasters)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Frankia
- **Qualifiers:** note=Elaeagnaceae; shrubs_and_trees_of_Northern_Hemisphere; salt-tolerant_species_common
- **Evidence:** observational
- **Source:** Elaeagnus ecology literature
- **Confidence:** high

### R-frankia-07
- **Subject:** taxon:Myrica and Comptonia (bayberries)
- **Relationship:** INTERACTS_WITH
- **Object:** microbe:Frankia
- **Qualifiers:** note=Myricaceae; shrubs_of_Northern_Hemisphere; some_species_inpeatlands
- **Evidence:** observational
- **Source:** Myrica ecology literature
- **Confidence:** high

## Ecological significance

### R-frankia-08
- **Subject:** process:actinorhizal_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:pioneer_species_nitrogen_input
- **Qualifiers:** note=actinorhizal_plants_are_important_pioneers_on_N-poor_substrates_volcanic_ash,_mine_spoils,_coastal_dunes; see `coastal_dune_psammophytes.md`
- **Evidence:** observational
- **Source:** ecological succession literature
- **Confidence:** high

### R-frankia-09
- **Subject:** process:actinorhizal_symbiosis
- **Relationship:** HAS_TRAIT
- **Object:** trait:independent_evolution_from_legume_symbiosis
- **Qualifiers:** note=actinorhizal_and_rhizobial_symbioses_evolved_independently; both_produce_root_nodules_but_with_different_bacteria_and_different_evolutionary_origins
- **Evidence:** comparative + phylogenomic
- **Source:** symbiosis evolution literature
- **Confidence:** high

## Linked corpus documents

- `legume_rhizobium.md` — rhizobial symbiosis
- `cyanobacteria_plant_symbioses.md` — cyanobacterial symbioses
- `legume_tripartite_symbiosis.md` — tripartite symbiosis
- `04_plant_evolution/` — convergent evolution of symbiosis
- `10_plant_ecology/` — ecological succession
