---
title: Relationship Records — *Arabidopsis thaliana* Flowering Time Genetics
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: arabidopsis_flowering_time
biological_scale: molecular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/arabidopsis_flowering_time.md
---

# Flowering Time in *Arabidopsis thaliana*

This cluster traces the molecular regulatory network controlling flowering time in the model plant *Arabidopsis thaliana* (L.) Heynh. — Brassicaceae, order Brassicales (APG IV). Flowering time is among the best-characterized quantitative traits in plant biology, integrating photoperiod, temperature (vernalization), autonomous, and gibberellin pathways. Gene symbols follow standard *Arabidopsis* nomenclature; orthologs exist across angiosperms but function is most directly established in this species.

## Environmental inputs

### R-araft-01
- **Subject:** process:photoperiodism
- **Relationship:** REGULATES
- **Object:** process:flowering_time
- **Qualifiers:** mechanism=day_length_sensing_via_phytochrome_and_cryptochrome
- **Evidence:** direct-experimental
- **Source:** flowering-time literature; corpus `07_plant_physiology/photoperiod` and `09_plant_development_and_reproduction/flowering`
- **Confidence:** high

### R-araft-02
- **Subject:** process:vernalization
- **Relationship:** REGULATES
- **Object:** process:flowering_time
- **Qualifiers:** direction=accelerates; requirement=cold_period_in_some_accessions
- **Evidence:** direct-experimental
- **Source:** vernalization literature (see `vernalization_epigenetics.md` in this folder)
- **Confidence:** high
- **Notes:** *A. thaliana* is a facultative long-day plant; vernalization requirement varies among natural accessions — a classic example of adaptive variation.

### R-araft-03
- **Subject:** hormone:gibberellin
- **Relationship:** REGULATES
- **Object:** process:flowering_time
- **Qualifiers:** direction=promotes; pathway=gibberellin-dependent (long-day-independent route)
- **Evidence:** direct-experimental
- **Source:** gibberellin pathway literature
- **Confidence:** high

## Central regulatory genes

### R-araft-04
- **Subject:** gene:CO (CONSTANS)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:photoperiodic_flowering_pathway
- **Qualifiers:** role=day_length_integration; peaks_at_dusk_under_long_days
- **Evidence:** direct-experimental
- **Source:** Putterill et al. 1995; corpus `08_plant_genetics_and_genomics`
- **Confidence:** high

### R-araft-05
- **Subject:** gene:CO
- **Relationship:** REGULATES
- **Object:** gene:FT (FLOWERING LOCUS T)
- **Qualifiers:** direction=activates; tissue=phloem_companion_cells
- **Evidence:** direct-experimental
- **Source:** *FT* regulation literature; see also `photoperiod_flowering_gene.md`
- **Confidence:** high

### R-araft-06
- **Subject:** gene:FT
- **Relationship:** ENCODES
- **Object:** protein:FT_protein (florigen)
- **Evidence:** direct-experimental
- **Source:** molecular literature
- **Confidence:** high

### R-araft-07
- **Subject:** protein:FT_protein
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:long_distance_flowering_signal
- **Qualifiers:** mechanism=phloem_translocation_to_shoot_apical_meristem
- **Evidence:** direct-experimental (correlative + grafting + labeling studies)
- **Source:** florigen transport literature (Corbesier et al. 2007; Tamaki et al. 2007)
- **Confidence:** high

### R-araft-08
- **Subject:** gene:TFL1 (TERMINAL FLOWER 1)
- **Relationship:** REGULATES
- **Object:** gene:FT
- **Qualifiers:** direction=represses; role=maintains_indeterminate_growth_before_floral_transition
- **Evidence:** direct-experimental
- **Source:** TFL1 literature; corpus `09_plant_development_and_reproduction`
- **Confidence:** high

### R-araft-09
- **Subject:** gene:SVP (SHORT VEGETATIVE PHASE)
- **Relationship:** REGULATES
- **Object:** gene:FT
- **Qualifiers:** direction=represses; complex_with=CO under_short_days
- **Evidence:** direct-experimental
- **Source:** SVP literature; Lee et al. 2000
- **Confidence:** high

### R-araft-10
- **Subject:** gene:FLC (FLOWERING LOCUS C)
- **Relationship:** REGULATES
- **Object:** gene:FT
- **Qualifiers:** direction=represses; epigenetic_state=see vernalization_epigenetics.md
- **Evidence:** direct-experimental
- **Source:** FLC literature; corpus `08_plant_genetics_and_genomics`
- **Confidence:** high

### R-araft-11
- **Subject:** gene:FLC
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:vernalization_memory
- **Qualifiers:** mechanism=Polycomb-mediated epigenetic silencing after cold
- **Evidence:** direct-experimental
- **Source:** vernalization literature
- **Confidence:** high

### R-araft-12
- **Subject:** gene:GI (GIGANTEA)
- **Relationship:** REGULATES
- **Object:** gene:CO
- **Qualifiers:** direction=activates; role=circadian clock output
- **Evidence:** direct-experimental
- **Source:** GI literature
- **Confidence:** high

## Integration and output

### R-araft-13
- **Subject:** gene:FT protein (at shoot apex)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:floral_meristem_identity_transition
- **Qualifiers:** partners=FD (FLOWERING LOCUS D); downstream=AP1/SOC1 activation
- **Evidence:** direct-experimental
- **Source:** apex identity literature
- **Confidence:** high

### R-araft-14
- **Subject:** process:flowering_time
- **Relationship:** HAS_TRAIT
- **Object:** trait:natural_variation
- **Qualifiers:** resource=1001_Genomes_panel; key_loci=FLC, FRIGIDA, CRYPTOCHROME2 (common examples)
- **Evidence:** direct-experimental (GWAS)
- **Source:** 1001 Genomes Consortium 2016, *Cell*; Atwell et al. 2010
- **Confidence:** high

### R-araft-15
- **Subject:** taxon:Arabidopsis_thaliana
- **Relationship:** USED_FOR
- **Object:** use:model_organism
- **Qualifiers:** evidence_level=established_agronomic (research use); justification=small_genome,_short_generation,transformable
- **Evidence:** observational
- **Source:** model-organism literature; corpus `20_research_methods`
- **Confidence:** high

### R-araft-16
- **Subject:** taxon:Arabidopsis_thaliana
- **Relationship:** HAS_TRAIT
- **Object:** trait:generation_time
- **Qualifiers:** value=~6 weeks seed-to-seed under optimal conditions (varies)
- **Evidence:** observational
- **Source:** standard lab protocols
- **Confidence:** high

## Caveats

- Gene functions are established primarily in *A. thaliana*; ortholog functions in crops require separate evidence (recorded per-species where relevant).
- Accessions differ markedly in vernalization requirement and photoperiod sensitivity; assertions above describe the canonical Col-0-type pathway unless qualified otherwise.

## Linked corpus documents

- `09_plant_development_and_reproduction/` — flowering induction and floral development
- `07_plant_physiology/` — photoperiodism, circadian clock
- `08_plant_genetics_and_genomics/` — QTL/GWAS methods
- `vernalization_epigenetics.md`, `photoperiod_flowering_gene.md` (this folder)
