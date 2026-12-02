---
title: Relationship Records — Halophyte Salt Exclusion and Tolerance
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: halophyte_salt_exclusion
biological_scale: cellular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/halophyte_salt_exclusion.md
---

# Halophyte Salt Exclusion and Tolerance Mechanisms

This cluster records the relationships of halophytes — salt-tolerant plants of saline soils and coastal habitats — focusing on the physiological mechanisms of salt exclusion, compartmentation, and osmotic adjustment. Halophytes span many unrelated families (Amaranthaceae, Chenopodiaceae s.l., Poaceae, Asteraceae, Brassicaceae, etc.) and represent convergent evolution of salt tolerance.

## Definition and distribution

### R-halophyte-01
- **Subject:** trait:halophytism
- **Relationship:** INTERACTS_WITH
- **Object:** habitat:saline_soils_coastal_marshes_and_inland_salt_depressions
- **Qualifiers:** definition=plants_tolerating_or_requiring_elevated_soil_or_water_salinity
- **Evidence:** observational
- **Source:** halophyte literature; corpus `11_plant_adaptations`
- **Confidence:** high

### R-halophyte-02
- **Subject:** taxon:halophytes (multiple families)
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_tolerance
- **Qualifiers:** mechanisms=salt_exclusion, salt_compartmentation, osmotic_adjustment, salt_secretion
- **Evidence:** direct-experimental
- **Source:** halophyte physiology literature
- **Confidence:** high

### R-halophyte-03
- **Subject:** taxon:Salicornia (glassworts, Amaranthaceae)
- **Relationship:** GROWS_IN
- **Object:** habitat:intertidal_salt_marshes
- **Qualifiers:** extreme_tolerance=among_most_salt_tolerant_angiosperms; succulent_succulence
- **Evidence:** observational
- **Source:** halophyte literature; POWO
- **Confidence:** high

## Mechanisms

### R-halophyte-04
- **Subject:** process:salt_exclusion_at_root
- **Relationship:** REGULATES
- **Object:** trait:leaf_salt_content
- **Qualifiers:** direction=reduces; mechanism=selective_uptake_and_xylem_ultrafiltration
- **Evidence:** direct-experimental
- **Source:** halophyte physiology literature
- **Confidence:** high

### R-halophyte-05
- **Subject:** structure:leaf_vacuoles
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:salt_compartmentation
- **Qualifiers:** mechanism=Na+_and_Cl-_sequestered_in_vacuoles; compatible_solutes_(glycine_betaine_proline)_balance_osmotic_potential
- **Evidence:** direct-experimental
- **Source:** halophyte biochemistry literature
- **Confidence:** high

### R-halophyte-06
- **Subject:** signal:glycine_betaine
- **Relationship:** REGULATES
- **Object:** process:osmotic_adjustment
- **Qualifiers:** role=compatible_solute_protecting_proteins_and_membranes
- **Evidence:** direct-experimental
- **Source:** osmolyte literature
- **Confidence:** high

### R-halophyte-07
- **Subject:** taxon:some_halophytes (e.g., *Avicennia*, *Spartina*, tamarisk relatives)
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_excretion_via_leaf_glands
- **Qualifiers:** mechanism=specialized_glands_excrete_NaCl_crystals_on_leaf_surface
- **Evidence:** direct-experimental
- **Source:** halophyte anatomy literature
- **Confidence:** high

### R-halophyte-08
- **Subject:** taxon:mangroves
- **Relationship:** HAS_TRAIT
- **Object:** trait:salt_exclusion_at_root_level
- **Qualifiers:** example=Avicennia_excludes_most_salt_at_roots; other_species_use_combined_strategies
- **Evidence:** direct-experimental
- **Source:** mangrove physiology literature; `mangrove_aerial_roots.md`
- **Confidence:** high

### R-halophyte-09
- **Subject:** trait:succulence
- **Relationship:** REGULATES
- **Object:** process:dilution_of_internal_salt_concentration
- **Qualifiers:** mechanism=water_storage_dilutes_salts_taken_up
- **Evidence:** direct-experimental
- **Source:** halophyte physiology literature
- **Confidence:** high

## Evolutionary and ecological context

### R-halophyte-10
- **Subject:** trait:salt_tolerance
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:convergent_evolution_across_families
- **Qualifiers:** note=salt_tolerance_evolved_independently_in_multiple_lineages; mechanisms_chemically_similar_but_genetically_distinct
- **Evidence:** comparative
- **Source:** halophyte evolution literature
- **Confidence:** medium
- **Notes:** The genetic basis of salt tolerance shows both convergence and divergence; specific gene-level claims require care.

### R-halophyte-11
- **Subject:** taxon:halophytes
- **Relationship:** GROWS_IN
- **Object:** habitat:coastal_marshes_and_inland_saline_depressions
- **Evidence:** observational
- **Source:** halophyte distribution literature
- **Confidence:** high

### R-halophyte-12
- **Subject:** taxon:halophytes
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:soil_stabilization_and_coastal_protection
- **Qualifiers:** context=marshes_and_coastal_barriers; also=forage_and_traditional_use
- **Evidence:** observational
- **Source:** coastal ecology literature
- **Confidence:** medium

### R-halophyte-13
- **Subject:** taxon:halophytes
- **Relationship:** HAS_TRAIT
- **Object:** trait:salinity_glycophyte_vs_halophyte_continuum
- **Qualifiers:** spectrum=obligate_halophytes_to_facultative_to_glycophytes; threshold_values_vary
- **Evidence:** comparative
- **Source:** halophyte ecology literature
- **Confidence:** medium

## Applied relevance

### R-halophyte-14
- **Subject:** taxon:halophytic_crops (e.g., *Salicornia*, *Atriplex*, *Kochia*)
- **Relationship:** USED_FOR
- **Object:** use:forage_and_emerging_salinity_crops
- **Qualifiers:** evidence_level=emerging_research; context=salinized_farmland_rehabilitation
- **Evidence:** field trials
- **Source:** salinity agriculture literature
- **Confidence:** medium

### R-halophyte-15
- **Subject:** trait:salt_tolerance_genes
- **Relationship:** PART_OF_PROCESS
- **Object:** process:crop_salt_tolerance_engineering
- **Qualifiers:** approach=transgenic_or_marker_assisted_introgression_into_cereals
- **Evidence:** direct-experimental (research stage)
- **Source:** crop biotechnology literature
- **Confidence:** medium
- **Notes:** Engineering salt tolerance into major crops remains incomplete; halophyte genes (e.g., *SOS* pathway, *NHX* transporters) are research targets.

## Linked corpus documents

- `11_plant_adaptations/` — halophyte adaptations
- `07_plant_physiology/` — osmoregulation, ion transport
- `12_plant_biochemistry/` — compatible solutes
- `mangrove_aerial_roots.md` (this folder)
- `17_conservation/` — coastal habitat protection
