---
title: Relationship Records — Dodder (*Cuscuta*) Stem Parasitism
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: parasitic_dodder
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/parasitic_dodder.md
---

# Dodder (*Cuscuta*) Stem Parasitism

This cluster records the relationships of dodder (*Cuscuta*, Convolvulaceae, order Solanales, APG IV) — a genus of ~100–200 species (estimates vary) of leafless, rootless stem parasites that twine around host plants and extract water and nutrients through specialized haustoria. Dodder is among the most damaging agricultural parasites and a model system for plant–plant parasitism research.

## Taxonomy and morphology

### R-dodder-01
- **Subject:** taxon:Cuscuta
- **Relationship:** BELONGS_TO
- **Object:** family:Convolvulaceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV 2016 (Convolvulaceae in Solanales)
- **Confidence:** high
- **Notes:** *Cuscuta* is nested within Convolvulaceae (bindweeds); it lost leaves and roots during evolution.

### R-dodder-02
- **Subject:** taxon:Cuscuta
- **Relationship:** HAS_TRAIT
- **Object:** trait:holoparasitic_stem_parasitism
- **Qualifiers:** losses=roots_and_leaves_absent; retains=photosynthetic_capacity_in_some_species_but_mostly_dependent_on_host
- **Evidence:** direct-experimental
- **Source:** parasitic plant literature; corpus `11_plant_adaptations/parasitism`
- **Confidence:** high

### R-dodder-03
- **Subject:** taxon:Cuscuta
- **Relationship:** HAS_TRAIT
- **Object:** trait:haustorium
- **Qualifiers:** structure=penetration_organ_that_invades_host_vascular_tissue; forms=searching_and_established_haustoria
- **Evidence:** direct-experimental (microscopy + transcriptomics)
- **Source:** haustorium literature
- **Confidence:** high

## Host interaction

### R-dodder-04
- **Subject:** taxon:Cuscuta
- **Relationship:** PARASITIZES
- **Object:** taxon:wide_host_range (most_dicotyledonous_crops_and_wild_plants)
- **Qualifiers:** host_range=very_broad_but_with_preferences; examples=tomato, potato, alfalfa, clover, many_weeds
- **Evidence:** observational + experimental
- **Source:** dodder host-range literature
- **Confidence:** high
- **Notes:** Dodder is unusually polyphagous — a single species can parasitize dozens of host species.

### R-dodder-05
- **Subject:** structure:haustorium
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:vascular_connection_and_resource_extraction
- **Qualifiers:** mechanism=xylem_and_phloem_connection; extracts=water_minerals_and_assimilates_including_carbon
- **Evidence:** direct-experimental (isotope tracing, microscopy)
- **Source:** haustorium physiology literature
- **Confidence:** high

### R-dodder-06
- **Subject:** process:host_recognition
- **Relationship:** REGULATES
- **Object:** process:haustorium_formation
- **Qualifiers:** cues=volatile_host_signals_and_touch; genes=host-induced_transcriptome_in_haustorium
- **Evidence:** direct-experimental (transcriptomic studies)
- **Source:** dodder molecular literature
- **Confidence:** high

### R-dodder-07
- **Subject:** taxon:Cuscuta
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_and_water_acquisition_from_host
- **Qualifiers:** outcome=host_damaged_or_killed; parasite_can_transfer_viruses_between_hosts
- **Evidence:** direct-experimental
- **Source:** dodder physiology literature
- **Confidence:** high

### R-dodder-08
- **Subject:** taxon:Cuscuta
- **Relationship:** INTERACTS_WITH
- **Object:** process:virus_vectoring
- **Qualifiers:** mechanism=dodder_transmits_plant_viruses_between_hosts; important_agricultural_pathway
- **Evidence:** direct-experimental
- **Source:** plant pathology literature
- **Confidence:** high

## Agricultural impact

### R-dodder-09
- **Subject:** taxon:Cuscuta
- **Relationship:** THREATENED_BY
- **Object:** use:crop_damage (economic_loss)
- **Qualifiers:** impact=significant_yield_losses_in_tomato_potato_alfalfa_and_other_crops; also_host_for_viruses
- **Evidence:** observational + economic_data
- **Source:** agricultural literature; `13_plant_pathology`
- **Confidence:** high

### R-dodder-10
- **Subject:** taxon:Cuscuta
- **Relationship:** USED_FOR
- **Object:** use:biological_control_target (management)
- **Qualifiers:** methods=pre-emergent_herbicides,_crop_rotation,_resistant_cultivars,_biocontrol_agents
- **Evidence:** observational
- **Source:** weed management literature
- **Confidence:** high
- **Notes:** Management is challenging; dodder seeds persist in soil seed banks.

## Evolutionary context

### R-dodder-11
- **Subject:** taxon:Cuscuta
- **Relationship:** HAS_TRAIT
- **Object:** trait:loss_of_autotrophy
- **Qualifiers:** mechanism=reduced_photosynthetic_genes_and_structures; retains_residual_photosynthetic_capacity_in_some_species
- **Evidence:** comparative (genome + transcriptome)
- **Source:** parasitic plant evolution literature
- **Confidence:** high

### R-dodder-12
- **Subject:** taxon:Cuscuta
- **Relationship:** DESCENDED_FROM
- **Object:** taxon:photosynthetic_convolvulaceous_ancestor
- **Evidence:** comparative
- **Source:** parasitic plant phylogenetics literature
- **Confidence:** high

### R-dodder-13
- **Subject:** taxon:Cuscuta
- **Relationship:** POLLINATED_BY
- **Object:** fauna:insects (flies, bees)
- **Qualifiers:** flowers=tiny_white_clusters; self-pollination_common
- **Evidence:** observational
- **Source:** dodder biology literature
- **Confidence:** medium

## Linked corpus documents

- `11_plant_adaptations/parasitic_plants.md`
- `13_plant_pathology/` — dodder as disease vector
- `14_agricultural_botany/` — weed management
- `04_plant_evolution/` — parasitism evolution, gene loss
- `mistletoe_parasitism.md` (this folder)
