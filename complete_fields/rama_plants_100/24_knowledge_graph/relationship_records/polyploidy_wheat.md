---
title: Relationship Records — Wheat Polyploidy and Domestication
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: polyploidy_wheat
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/polyploidy_wheat.md
---

# Wheat Polyploidy and Domestication

This cluster records the relationships of wheat (*Triticum* spp., Poaceae, order Poales) — the polyploid nature of modern bread wheat and its domestication history. Bread wheat (*Triticum aestivum*) is hexaploid (AABBDD, 2n=6x=42), formed by hybridization between three diploid ancestors; this polyploidy underlies wheat's genetic complexity, adaptability, and global importance.

## Taxonomy and ploidy

### R-wheat-01
- **Subject:** taxon:Triticum aestivum (bread wheat)
- **Relationship:** BELONGS_TO
- **Object:** family:Poaceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV
- **Confidence:** high

### R-wheat-02
- **Subject:** taxon:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:ploidy_level
- **Qualifiers:** value=hexaploid (2n=6x=42); genomes=AABBDD_from_three_diploid_ancestors
- **Evidence:** direct-experimental (cytogenetics)
- **Source:** wheat genetics literature
- **Confidence:** high

### R-wheat-03
- **Subject:** taxon:Triticum aestivum
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:Triticum turgidum (durum wheat, tetraploid AABB)
- **Qualifiers:** event=hybridization_with_diploid_donor_contributing_D_genome
- **Evidence:** direct-experimental (cytogenetic reconstruction)
- **Source:** wheat evolution literature
- **Confidence:** high

### R-wheat-04
- **Subject:** taxon:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:allopolyploidy
- **Qualifiers:** genomes=A_from_Triticum_urartu,_B_from_related_Aegilops,_D_from_Aegilops_tauschii
- **Evidence:** comparative (genomics)
- **Source:** wheat genome literature
- **Confidence:** high

## Domestication history

### R-wheat-05
- **Subject:** crop:Triticum aestivum (bread wheat)
- **Relationship:** DOMESTICATED_FROM
- **Object:** wild_Triticum_and_Aegilops_ancestors
- **Qualifiers:** region=Fertile_Crescent_and_Caucasus_region; timing=Neolithic_period_and_later_polyploidization_events
- **Evidence:** archaeological + molecular
- **Source:** wheat domestication literature; corpus `14_agricultural_botany`
- **Confidence:** high

### R-wheat-06
- **Subject:** crop:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:domestication_traits
- **Qualifiers:** traits=non-shattering_rachis,_larger_seeds,_free-threshing_in_some_varieties,_shorter_straw
- **Evidence:** comparative (archaeological + genetic)
- **Source:** crop domestication literature
- **Confidence:** high

### R-wheat-07
- **Subject:** crop:Triticum aestivum
- **Relationship:** CULTIVATED_AS
- **Object:** use:food (bread,_pasta,_noodles)
- **Qualifiers:** evidence_level=established_agronomic; significance=one_of_world's_most_important_crops
- **Evidence:** observational
- **Source:** FAO statistics; `crop_species_catalogue.md`
- **Confidence:** high

## Genetic and genomic features

### R-wheat-08
- **Subject:** taxon:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:large_and_complex_genome
- **Qualifiers:** genome_size=~17 Gb (hexaploid,_three_subgenomes); note=reference_genome_available_since_2018
- **Evidence:** direct-experimental (genome sequencing)
- **Source:** IWGSC 2018 wheat reference genome
- **Confidence:** high

### R-wheat-09
- **Subject:** taxon:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:homoeologous_genomes
- **Qualifiers:** structure=A_B_D_subgenomes_with_high_sequence_similarity; consequence=complex_gene_interactions
- **Evidence:** direct-experimental
- **Source:** wheat genomics literature
- **Confidence:** high

### R-wheat-10
- **Subject:** process:polyploidy
- **Relationship:** REGULATES
- **Object:** trait:wheat_adaptability_and_yield_potential
- **Qualifiers:** mechanism=genetic_buffering_and_novel_gene_combinations_from_multiple_genomes
- **Evidence:** comparative + experimental
- **Source:** polyploidy literature
- **Confidence:** high

## Global importance

### R-wheat-11
- **Subject:** taxon:Triticum aestivum
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:global_cultivation
- **Qualifiers:** major_producers=China,_India,_Russia,_US,_Canada,_Australia,_EU,_Pakistan,_Ukraine
- **Evidence:** observational (FAO data)
- **Source:** FAO crop statistics
- **Confidence:** high

### R-wheat-12
- **Subject:** taxon:Triticum aestivum
- **Relationship:** PROVIDES
- **Object:** product:grain
- **Qualifiers:** uses=food_staple_for_billions_of_people; also_feed_and_biofuel
- **Evidence:** observational
- **Source:** FAO statistics
- **Confidence:** high

### R-wheat-13
- **Subject:** taxon:Triticum aestivum
- **Relationship:** HAS_TRAIT
- **Object:** trait:C3_photosynthesis
- **Qualifiers:** context=wheat_is_C3_while_other_major_cereals_(maize,sorghum)_are_C4; temperature_sensitivity
- **Evidence:** direct-experimental
- **Source:** crop physiology literature
- **Confidence:** high
- **Notes:** Wheat's C3 physiology makes it more heat-sensitive than C4 cereals — relevant to climate change impacts.

## Related cereals

### R-wheat-14
- **Subject:** taxon:Triticum turgidum (durum)
- **Relationship:** HAS_TRAIT
- **Object:** trait:tetraploid_ploidy
- **Qualifiers:** value=tetraploid (2n=4x=28); used_for_pasta
- **Evidence:** direct-experimental
- **Source:** wheat genetics literature
- **Confidence:** high

### R-wheat-15
- **Subject:** taxon:other_polyploid_crops (e.g., *Gossypium hirsutum* cotton, some_strawberries,*Brassica_napus_rapeseed)
- **Relationship:** HAS_TRAIT
- **Object:** trait:allopolyploidy
- **Qualifiers:** note=polyploidy_is_widespread_in_crops; wheat_is_textbook_example_of_natural_polyploid_domestication
- **Evidence:** comparative
- **Source:** crop evolution literature
- **Confidence:** high

## Linked corpus documents

- `14_agricultural_botany/` — wheat and cereals
- `08_plant_genetics_and_genomics/` — wheat genome, polyploidy genetics
- `04_plant_evolution/` — polyploidy and domestication
- `crop_species_catalogue.md` (this corpus, `25_datasets_and_catalogues/`)
