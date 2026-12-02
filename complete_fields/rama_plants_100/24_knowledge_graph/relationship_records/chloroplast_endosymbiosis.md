---
title: Relationship Records — Chloroplast Endosymbiosis and Plastid Evolution
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: chloroplast_endosymbiosis
biological_scale: cellular
document_type: dataset
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/chloroplast_endosymbiosis.md
---

# Chloroplast Endosymbiosis and Plastid Evolution

This cluster records the relationships of chloroplast endosymbiosis — the primary endosymbiotic event that gave rise to photosynthetic eukaryotes and the subsequent evolution of plastids in Viridiplantae. The chloroplast is a double-membrane-bound organelle derived from an ancestral cyanobacterium, containing its own reduced genome and performing photosynthesis.

## Endosymbiotic origin

### R-endo-01
- **Subject:** structure:chloroplast
- **Relationship:** DESCENDED_FROM
- **Object:** microbe:cyanobacterium (ancestral endosymbiont)
- **Qualifiers:** event=primary_endosymbiosis; timing=~1.5–2 billion years ago (estimates vary)
- **Evidence:** comparative (genomics + cell biology)
- **Source:** endosymbiosis literature; corpus `04_plant_evolution/origins`
- **Confidence:** high
- **Notes:** The exact timing and number of primary endosymbiotic events remain debated; the single-origin hypothesis for Archaeplastida is dominant but not universally accepted.

### R-endo-02
- **Subject:** structure:chloroplast
- **Relationship:** HAS_TRAIT
- **Object:** trait:double_membrane_and_thylakoid_structure
- **Qualifiers:** membranes=outer_and_inner_from_host_and_endosymbiont_respectively; thylakoids=internal_membrane_system
- **Evidence:** direct-experimental (ultrastructure + genomics)
- **Source:** plastid biology literature
- **Confidence:** high

### R-endo-03
- **Subject:** structure:chloroplast
- **Relationship:** HAS_TRAIT
- **Object:** trait:reduced_genome
- **Qualifiers:** genome_size=~100–200 kb in most land plants (varies); genes_transferred_to_nucleus=majority
- **Evidence:** direct-experimental (plastid genomics)
- **Source:** plastid genome literature; corpus `08_plant_genetics_and_genomics`
- **Confidence:** high

## Gene transfer and integration

### R-endo-04
- **Subject:** process:endosymbiotic_gene_transfer (EGT)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nuclear_localization_of_plastid_genes
- **Qualifiers:** mechanism=DNA_transfer_from_plastid_to_nucleus_over_evolutionary_time; proteins_reimported_via_transit_peptides
- **Evidence:** comparative (genomics)
- **Source:** endosymbiosis literature
- **Confidence:** high

### R-endo-05
- **Subject:** gene:rbcL
- **Relationship:** LOCATED_IN
- **Object:** structure:chloroplast_genome
- **Qualifiers:** note=rbcL_encodes_RuBisCO_large_subunit; retained_in_plastid_genome_in_most_land_plants
- **Evidence:** direct-experimental
- **Source:** plastid genomics literature
- **Confidence:** high

### R-endo-06
- **Subject:** protein:photosynthetic_proteins
- **Relationship:** IMPORTED_INTO
- **Object:** structure:chloroplast
- **Qualifiers:** mechanism=nuclear-encoded_proteins_synthesized_in_cytosol_and_imported_via_TOC_TIC_complexes
- **Evidence:** direct-experimental
- **Source:** plastid protein import literature
- **Confidence:** high

## Photosynthesis and metabolism

### R-endo-07
- **Subject:** structure:chloroplast
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:photosynthesis
- **Qualifiers:** components=light_reactions_in_thylakoids,_Calvin_cycle_in_stroma
- **Evidence:** direct-experimental
- **Source:** photosynthesis literature; `07_plant_physiology/photosynthesis_overview.md`
- **Confidence:** high

### R-endo-08
- **Subject:** structure:chloroplast
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:other_metabolic_functions
- **Qualifiers:** includes=amino_acid_synthesis,_fatty_acid_synthesis,_starch_synthesis,_secondary_metabolite_precursors
- **Evidence:** direct-experimental
- **Source:** plastid metabolism literature
- **Confidence:** high

### R-endo-09
- **Subject:** structure:chloroplast
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:photorespiration_and_starch_metabolism
- **Qualifiers:** context=interacts_with_mitochondria_and_peroxisomes
- **Evidence:** direct-experimental
- **Source:** photorespiration literature
- **Confidence:** high

## Plastid types and development

### R-endo-10
- **Subject:** structure:plastid
- **Relationship:** HAS_TRAIT
- **Object:** trait:plastid_types
- **Qualifiers:** types=chloroplast_photosynthetic,_chromoplast_pigmented,_leucoplast_non-pigmented,_etioplast_dark-grown,_amyloplast_starch,_elaioplast_oil
- **Evidence:** direct-experimental
- **Source:** plastid biology literature
- **Confidence:** high

### R-endo-11
- **Subject:** structure:proplastid
- **Relationship:** DIFFERENTIATES_INTO
- **Object:** structure:chloroplast_and_other_plastid_types
- **Qualifiers:** mechanism=tissue-specific_and_developmental_signaling
- **Evidence:** direct-experimental
- **Source:** plastid development literature
- **Confidence:** high

### R-endo-12
- **Subject:** taxon:Viridiplantae
- **Relationship:** HAS_TRAIT
- **Object:** trait:primary_endosymbiotic_chloroplast
- **Qualifiers:** note=all_green_plants_share_chloroplast_origin_from_single_primary_endosymbiosis
- **Evidence:** comparative
- **Source:** plant evolution literature
- **Confidence:** high

## Secondary endosymbiosis (context)

### R-endo-13
- **Subject:** microbe:eukaryotic_algae_with_secondary_plastids
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:red_or_green_algae engulfed_by_other_eukaryotes
- **Qualifiers:** context=secondary_and_tertiary_endosymbiosis_in_some_lineages; NOT_in_Viridiplantae
- **Evidence:** comparative
- **Source:** endosymbiosis literature
- **Confidence:** high
- **Notes:** Secondary endosymbiosis occurred in some algae (e.g., Euglenozoa, Chromalveolata sensu lato) but NOT in green plants proper.

## Evolutionary significance

### R-endo-14
- **Subject:** process:chloroplast_endosymbiosis
- **Relationship:** ENABLED
- **Object:** process:oxygenic_photosynthesis_in_eukaryotes
- **Qualifiers:** consequence=foundation_of_most_food_chains_and_atmospheric_oxygen_history
- **Evidence:** comparative + model-based-inference
- **Source:** Earth system science literature
- **Confidence:** high

### R-endo-15
- **Subject:** taxon:Viridiplantae
- **Relationship:** DESCENDED_FROM
- **Object:** microbe:streptophyte_algal_ancestor
- **Qualifiers:** context=chloroplast_was_acquired_before_plant_terrestrialization
- **Evidence:** comparative
- **Source:** plant evolution literature; `04_plant_evolution`
- **Confidence:** high

## Linked corpus documents

- `04_plant_evolution/` — origins of plants, endosymbiosis
- `05_plant_cell_biology/` — chloroplast structure and function
- `07_plant_physiology/photosynthesis_overview.md` — photosynthetic machinery
- `08_plant_genetics_and_genomics/` — plastid genomics
