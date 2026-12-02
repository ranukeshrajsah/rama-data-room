---
title: Relationship Records — Angiosperm Origins and Early Diversification
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: angiosperm_origin
biological_scale: organismal
document_type: dataset
evidence_type: comparative
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/angiosperm_origin.md
---

# Angiosperm Origins and Early Diversification

This cluster records the relationships of angiosperm (flowering plant) origins — the evolutionary emergence of flowers, fruits, double fertilization, and the subsequent diversification into the ~300,000+ species (estimates vary) of modern angiosperms. The exact origin remains debated: candidates include gymnosperm ancestors (possibly Gnetales-related or Bennettitales-like), with the earliest unambiguous angiosperms appearing in the Early Cretaceous (~140–130 million years ago).

## Evolutionary position

### R-angio-01
- **Subject:** taxon:angiosperms
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:gymnosperm_ancestor (extinct_or_extant)
- **Qualifiers:** timing=Cretaceous_radiation; ancestor_identity=debated_(possibly_Gnetales_related_or_Bennettitales-like)
- **Evidence:** comparative (molecular + fossil)
- **Source:** angiosperm origin literature; corpus `04_plant_evolution`
- **Confidence:** medium
- **Notes:** The closest living relatives of angiosperms are likely gymnosperms (Gnetales, cycads, Ginkgo, conifers); exact sister-group relationship remains unresolved.

### R-angio-02
- **Subject:** taxon:angiosperms
- **Relationship:** HAS_TRAIT
- **Object:** trait:flower_and_fruit
- **Qualifiers:** innovations=flower_with_perianth,_ovules_enclosed_in_carpel,_double_fertilization,_fruit_development
- **Evidence:** comparative + fossil
- **Source:** angiosperm evolution literature
- **Confidence:** high

### R-angio-03
- **Subject:** process:angiosperm_radiation
- **Relationship:** REGULATES
- **Object:** trait:angiosperm_diversity
- **Qualifiers:** mechanism=rapid_diversification_in_Cretaceous_and_Paleogene; drivers=co-evolution_with_pollinators,_whole-genome_duplications,_key_innovations
- **Evidence:** comparative + fossil
- **Source:** angiosperm diversification literature
- **Confidence:** high

## Early angiosperms

### R-angio-04
- **Subject:** taxon:basal_angiosperms (e.g., *Amborella*, Nymphaeales, Austrobaileyales)
- **Relationship:** BELONGS_TO
- **Object:** taxon:ANGIOSPERMS (basal_lineages)
- **Evidence:** taxonomic-interpretation + molecular
- **Source:** APG IV 2016; angiosperm phylogenetics
- **Confidence:** high

### R-angio-05
- **Subject:** taxon:Amborella_trichopoda
- **Relationship:** BELONGS_TO
- **Object:** taxon:basal_angiosperm (earliest_diverging_lineage)
- **Qualifiers:** significance=most_basal_living_angiosperm; genome_sequenced
- **Evidence:** molecular phylogenetics
- **Source:** Amborella genome literature; APG IV
- **Confidence:** high

### R-angio-06
- **Subject:** taxon:Nymphaeales (water lilies)
- **Relationship:** BELONGS_TO
- **Object:** taxon:basal_angiosperms
- **Evidence:** taxonomic-interpretation + molecular
- **Source:** APG IV 2016
- **Confidence:** high

### R-angio-07
- **Subject:** taxon:eudicots_and_monocots
- **Relationship:** BELONGS_TO
- **Object:** taxon:ANGIOSPERMS
- **Qualifiers:** split=major_angiosperm_lineages_after_basal_divergence
- **Evidence:** molecular phylogenetics
- **Source:** APG IV 2016
- **Confidence:** high

## Key innovations

### R-angio-08
- **Subject:** taxon:angiosperms
- **Relationship:** HAS_TRAIT
- **Object:** trait:double_fertilization
- **Qualifiers:** mechanism=one_sperm_fertilizes_egg,_another_fuses_with_polar_nuclei_to_form_endosperm
- **Evidence:** direct-experimental (model species) + comparative
- **Source:** plant reproduction literature
- **Confidence:** high

### R-angio-09
- **Subject:** taxon:angiosperms
- **Relationship:** HAS_TRAIT
- **Object:** trait:enclosed_ovules_in_carpel
- **Qualifiers:** consequence=protection_and_development_of_seeds_in_fruit
- **Evidence:** comparative
- **Source:** angiosperm morphology literature
- **Confidence:** high

### R-angio-10
- **Subject:** taxon:angiosperms
- **Relationship:** HAS_TRAIT
- **Object:** trait:pollen_tube_guided_double_fertilization
- **Qualifiers:** mechanism=pollen_tube_delivers_sperm_cells_to_embryo_sac
- **Evidence:** direct-experimental
- **Source:** plant reproduction literature
- **Confidence:** high

## Coevolution and diversification drivers

### R-angio-11
- **Subject:** process:angiosperm_insect_coevolution
- **Relationship:** REGULATES
- **Object:** trait:angiosperm_diversification
- **Qualifiers:** mechanism=pollinator-mediated_selection_drives_floral_diversification; also_herbivore_pressure
- **Evidence:** comparative + fossil
- **Source:** coevolution literature; corpus `04_plant_evolution`
- **Confidence:** high

### R-angio-12
- **Subject:** process:whole_genome_duplications
- **Relationship:** REGULATES
- **Object:** trait:angiosperm_genetic_innovation
- **Qualifiers:** context=multiple_WGD_events_in_early_angiosperm_evolution_and_later_radiations
- **Evidence:** comparative (genomics)
- **Source:** angiosperm genomics literature
- **Confidence:** high

### R-angio-13
- **Subject:** taxon:angiosperms
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects_birds_mammals_and_wind
- **Qualifiers:** diversity=extremely_diverse_pollination_syndromes; coevolution_with_animals_key_driver
- **Evidence:** observational
- **Source:** pollination biology literature
- **Confidence:** high

## Modern diversity

### R-angio-14
- **Subject:** taxon:angiosperms
- **Relationship:** HAS_TRAIT
- **Object:** trait:dominance_of_land_plant_diversity
- **Qualifiers:** proportion=>~90%_of_plant_species_(estimates_vary); dominant_in_most_habitats
- **Evidence:** comparative
- **Source:** plant diversity literature; POWO
- **Confidence:** high

### R-angio-15
- **Subject:** taxon:angiosperms
- **Relationship:** USED_FOR
- **Object:** use:most_crops_and_economic_plants
- **Qualifiers:** significance=overwhelming_majority_of_food_fiber_medicine_ornamental_crops
- **Evidence:** observational
- **Source:** agricultural statistics; `14_agricultural_botany`
- **Confidence:** high

## Linked corpus documents

- `04_plant_evolution/` — angiosperm origins and radiation
- `03_plant_diversity/` — angiosperm classification
- `02_taxonomy_and_systematics/` — APG classification
- `09_plant_development_and_reproduction/` — flower development
- `coevolution_pollinator_syndrome.md` (this folder)
