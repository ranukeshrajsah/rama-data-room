---
title: Relationship Records — Legume–Rhizobium Symbiosis and Biological Nitrogen Fixation
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: legume_rhizobium
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/legume_rhizobium.md
---

# The Legume–Rhizobium Symbiosis

This cluster records the interactions between legumes (Fabaceae, order Fabales, APG IV) and rhizobial bacteria (*Rhizobium*, *Bradyrhizobium*, *Sinorhizobium/Ensifer*, *Mesorhizobium*, and relatives in Rhizobiaceae) that produce root nodules and fix atmospheric N₂. Legumes are the largest family of nitrogen-fixing plants; most (not all) species can nodulate, and the symbiosis is a cornerstone of both natural and agricultural nitrogen cycling.

## Symbiont identity and host range

### R-legume-01
- **Subject:** taxon:Fabaceae (approx. 700–750 genera, 19,000–20,000 species — estimates vary)
- **Relationship:** BELONGS_TO
- **Object:** order:Fabales
- **Evidence:** taxonomic-interpretation
- **Source:** APG IV 2016; POWO; LPWG 2017 (*Legume Phylogeny Working Group*)
- **Confidence:** high

### R-legume-02
- **Subject:** taxon:Fabaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:root_nodulation
- **Qualifiers:** prevalence=majority_but_not_universal; exceptions=some_basal_lineages_and_tribes_non_nodulating
- **Evidence:** comparative (phylogenetic + nodule surveys)
- **Source:** legume phylogeny literature; Sprent corpus work
- **Confidence:** high
- **Notes:** Nodule-forming ability has been lost in several lineages; "legumes fix nitrogen" is a useful approximation, not a law.

### R-legume-03
- **Subject:** taxon:Fabaceae
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:rhizobial_bacteria (multiple genera)
- **Qualifiers:** interaction_type=mutualism; host_specificity=varies_genotype_specific
- **Evidence:** direct-experimental (cross-inoculation studies)
- **Source:** rhizobium literature; corpus `10_plant_ecology/microbiome`
- **Confidence:** high

### R-legume-04
- **Subject:** microbe:rhizobial_bacteria
- **Relationship:** INTERACTS_WITH
- **Object:** plant:legume_root_hairs
- **Qualifiers:** recognition=flavonoid_signals_from_host_recruit_bacteria
- **Evidence:** direct-experimental
- **Source:** signal-exchange literature (nod factor signaling)
- **Confidence:** high

## Nodules and nitrogen fixation

### R-legume-05
- **Subject:** structure:root_nodule
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** tissue_zone=bacteroid-containing_cells; oxygen_control=leghemoglobin
- **Evidence:** direct-experimental (acetylene reduction, 15N assays)
- **Source:** nodule physiology literature
- **Confidence:** high

### R-legume-06
- **Subject:** protein:leghemoglobin
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:oxygen_scavenging_in_nodule
- **Qualifiers:** function=binds_O2_while_maintaining_low_free_O2_for_nitrogenase
- **Evidence:** direct-experimental
- **Source:** nodule biochemistry literature
- **Confidence:** high

### R-legume-07
- **Subject:** process:biological_nitrogen_fixation
- **Relationship:** REGULATES
- **Object:** process:nitrogen_availability (soil/plant)
- **Qualifiers:** direction=adds_biologically_fixed_N; scale=nodule_and_rhizosphere
- **Evidence:** direct-experimental + field measurement
- **Source:** agronomy literature; corpus `07_plant_physiology/nutrients`
- **Confidence:** high

### R-legume-08
- **Subject:** taxon:legume_crops (soybean, common bean, pea, chickpea, alfalfa, clovers, peanut)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:rhizobial_bacteria
- **Qualifiers:** context=agriculture; inoculation=common_practice
- **Evidence:** observational + experimental
- **Source:** `14_agricultural_botany/` pulses and forages; `crop_species_catalogue.md`
- **Confidence:** high

### R-legume-09
- **Subject:** process:biological_nitrogen_fixation
- **Relationship:** REGULATES
- **Object:** process:crop_protein_production
- **Qualifiers:** context=low_input_and_organic_systems; advantage=reduced_fertilizer_N_requirement
- **Evidence:** field trials
- **Source:** legume agronomy literature
- **Confidence:** high

## Carbon–nitrogen exchange and costs

### R-legume-10
- **Subject:** taxon:Fabaceae (nodule-bearing)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:photosynthate_allocation_to_nodules
- **Qualifiers:** carbon_cost=significant_fraction_of_daily_assimilation (estimates ~4–16%, varies)
- **Evidence:** direct-experimental (14C labeling)
- **Source:** nodule carbon-cost literature
- **Confidence:** medium
- **Notes:** The carbon cost of fixation is substantial but varies with environment; under N-rich or drought conditions the symbiosis can be downregulated.

### R-legume-11
- **Subject:** process:biological_nitrogen_fixation
- **Relationship:** REGULATES
- **Object:** trait:nitrogen_use_efficiency
- **Qualifiers:** direction=positive; also=soil_N_fertility_feedback_suppresses_nodulation
- **Evidence:** direct-experimental
- **Source:** symbiosis regulation literature
- **Confidence:** high

### R-legume-12
- **Subject:** gene:NIN (NODULE INCEPTION)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:nodule_development
- **Qualifiers:** conserved_across=legumes_and_some_non_legumes_with_nodulation
- **Evidence:** direct-experimental
- **Source:** nodule genetics literature; corpus `08_plant_genetics_and_genomics`
- **Confidence:** high

### R-legume-13
- **Subject:** gene:ERN / NSP (symbiotic transcription factors)
- **Relationship:** REGULATES
- **Object:** process:nodulation_gene_program
- **Qualifiers:** pathway=common_symbiotic_signaling_pathway_shared_with_mycorrhizae
- **Evidence:** direct-experimental
- **Source:** symbiosis signaling literature
- **Confidence:** high
- **Notes:** The common symbiotic pathway (CSSP) shared by rhizobia and AM fungi is a major finding of the last two decades.

## Ecological and evolutionary context

### R-legume-14
- **Subject:** taxon:Fabaceae
- **Relationship:** DOMINATES
- **Object:** habitat:tropical_and_subtropical_grasslands_and_savannas
- **Qualifiers:** mechanism=high_N_input_supports_productivity; also_pioneer_species
- **Evidence:** observational
- **Source:** savanna ecology literature; corpus `10_plant_ecology`
- **Confidence:** high

### R-legume-15
- **Subject:** taxon:Fabaceae
- **Relationship:** USED_FOR
- **Object:** use:green_manure_and_cover_crop
- **Qualifiers:** evidence_level=established_agronomic
- **Evidence:** field trials
- **Source:** `14_agricultural_botany/` soil fertility chapters
- **Confidence:** high

### R-legume-16
- **Subject:** taxon:Fabaceae
- **Relationship:** HAS_TRAIT
- **Object:** trait:compound_leaves_and_papilionaceous_corolla (subfamily Faboideae)
- **Qualifiers:** note=papilionate_flower=keel_wings_banner; characteristic_of_"papilionoid"_clade
- **Evidence:** observational
- **Source:** legume morphology literature
- **Confidence:** high

## Non-legume nitrogen fixers (boundary)

### R-legume-17
- **Subject:** taxon:non_legume_N_fixers (e.g., actinorhizal plants: *Alnus*, *Casuarina*, *Myrica*; and cyanobacterial associations in cycads, *Gunnera*, *Azolla*)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:biological_nitrogen_fixation
- **Qualifiers:** symbiont=Frankia (actinorhizal) or cyanobacteria; independent_of_Rhizobium
- **Evidence:** direct-experimental
- **Source:** nitrogen fixation literature; corpus `10_plant_ecology`
- **Confidence:** high
- **Notes:** Actinorhizal symbiosis is phylogenetically scattered across rosid orders — convergence on N fixation independent of Fabaceae.

## Linked corpus documents

- `10_plant_ecology/` — nutrient cycling, microbiome
- `14_agricultural_botany/` — pulses, forages, green manures
- `07_plant_physiology/` — nitrogen nutrition, nodule physiology
- `12_plant_biochemistry/` — flavonoids, nod factors, strigolactones
