---
title: Relationship Records — Artemisinin from *Artemisia annua*
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: artemisinin_sweetwormwood
biological_scale: molecular
document_type: dataset
evidence_type: mixed
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/artemisinin_sweetwormwood.md
---

# Artemisinin from Sweet Wormwood (*Artemisia annua*)

This cluster records the relationships linking the medicinal plant *Artemisia annua* L. (Asteraceae) to artemisinin — the sesquiterpene lactone that became the foundation of modern antimalarial therapy. The artemisinin story is a landmark case of traditional knowledge meeting modern pharmacology, plant biotechnology, and global health.

## Taxonomy and natural product

### R-art-01
- **Subject:** taxon:Artemisia_annua
- **Relationship:** BELONGS_TO
- **Object:** family:Asteraceae
- **Evidence:** taxonomic-interpretation
- **Source:** POWO; APG IV
- **Confidence:** high

### R-art-02
- **Subject:** taxon:Artemisia_annua
- **Relationship:** PRODUCES
- **Object:** product:artemisinin
- **Qualifiers:** compound_type=sesquiterpene_lactone_with_endoperoxide_bridge; concentration=varies_by_tissue_and_cultivar (~0.1–1%+ of dry leaf weight)
- **Evidence:** direct-experimental
- **Source:** phytochemistry literature
- **Confidence:** high

### R-art-03
- **Subject:** process:artemisinin_biosynthesis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:sesquiterpene_metabolism
- **Qualifiers:** pathway=mevalonate_or_MEP_pathway_to_amorphadiene_then_oxidation_steps
- **Evidence:** direct-experimental (enzyme characterization)
- **Source:** artemisinin biosynthesis literature
- **Confidence:** high

## Biosynthetic pathway

### R-art-04
- **Subject:** gene:ADS (amorphadiene synthase)
- **Relationship:** ENCODES
- **Object:** protein:amorphadiene_synthase
- **Qualifiers:** role=commits_geranyl_pyrophosphate_to_amorphadiene_olefin
- **Evidence:** direct-experimental
- **Source:** artemisinin pathway literature (Bertea et al.)
- **Confidence:** high

### R-art-05
- **Subject:** protein:CYP71AV1 (amorphadiene oxidase)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:artemisinin_biosynthesis
- **Qualifiers:** role=oxidizes_amorphadiene_toward_artemisinic_acid; requires_P450_and_reductase_partner
- **Evidence:** direct-experimental
- **Source:** artemisinin pathway literature
- **Confidence:** high

### R-art-06
- **Subject:** gene:DBR2 (double bond reductase 2)
- **Relationship:** REGULATES
- **Object:** process:artemisinic_acid_vs_dihydroartemisinic_acid_branch
- **Qualifiers:** role=determines_ratio_of_artemisinic_to_dihydroartemisinic_acid; affects_final_artemisinin_yield
- **Evidence:** direct-experimental
- **Source:** artemisinin pathway literature
- **Confidence:** high

### R-art-07
- **Subject:** process:artemisinin_biosynthesis
- **Relationship:** REGULATES
- **Object:** trait:artemisinin_content
- **Qualifiers:** factors=genotype,_environment,_harvest_timing,_tissue_type
- **Evidence:** direct-experimental + observational
- **Source:** artemisinin agronomy literature
- **Confidence:** high

## Traditional and clinical use

### R-art-08
- **Subject:** taxon:Artemisia_annua
- **Relationship:** USED_FOR
- **Object:** use:traditional_medicine (malaria treatment in Chinese traditional medicine)
- **Qualifiers:** evidence_level=traditional_use; history=Ge_Hong's_"Emergency_Formulas"_~340 CE_describes_Artemisia_use
- **Evidence:** historical + ethnobotanical
- **Source:** `16_ethnobotany/` medicinal plants
- **Confidence:** high

### R-art-09
- **Subject:** product:artemisinin
- **Relationship:** USED_FOR
- **Object:** use:antimalarial_therapy
- **Qualifiers:** evidence_level=clinical; mechanism=endoperoxide_bridge_activated_by_heme_in_parasite_generating_reactive_oxygen_species
- **Evidence:** clinical trials + WHO guidelines
- **Source:** WHO antimalarial guidelines; clinical literature
- **Confidence:** high
- **Notes:** Artemisinin-based combination therapies (ACTs) are WHO-recommended first-line treatment for falciparum malaria.

### R-art-10
- **Subject:** product:artemether_lumefantrine_and_other_ACTs
- **Relationship:** USED_FOR
- **Object:** use:antimalarial_combination_therapy
- **Qualifiers:** rationale=combination_reduces_resistance_risk; WHO_first-line_for_P._falciparum
- **Evidence:** clinical
- **Source:** WHO guidelines; `13_plant_pathology` or `17_conservation` health-related docs
- **Confidence:** high

### R-art-11
- **Subject:** taxon:Artemisia_annua
- **Relationship:** USED_FOR
- **Object:** use:pharmaceutical_production
- **Qualifiers:** production=field_cultivation_plus_semisynthetic_and_biosynthetic_approaches; Artemisinin_steaming_yield_improved_by_transgenic_or_metabolic_engineering
- **Evidence:** direct-experimental + observational
- **Source:** artemisinin production literature
- **Confidence:** high

## Production and biotechnology

### R-art-12
- **Subject:** process:artemisinin_production
- **Relationship:** PART_OF_PROCESS
- **Object:** process:semisynthetic_artemisinin_production
- **Qualifiers:** approach=yeast_engineered_to_produce_artemisinic_acid_then_chemical_conversion; commercialized_by_Sanofi
- **Evidence:** direct-experimental
- **Source:** semisynthetic artemisinin literature (Ro et al. 2006)
- **Confidence:** high

### R-art-13
- **Subject:** taxon:Artemisia_annua
- **Relationship:** USED_FOR
- **Object:** use:crop_cultivation
- **Qualifiers:** evidence_level=established_agronomic; major_producers=China,_India,_Kenya,_other_countries; low-input_crop
- **Evidence:** observational (FAO data)
- **Source:** artemisinin supply chain literature
- **Confidence:** high

### R-art-14
- **Subject:** process:artemisinin_content_enhancement
- **Relationship:** REGULATES
- **Object:** trait:crop_yield
- **Qualifiers:** approaches=breeding_for_high_content,_optimal_harvest,_post-harvest_processing
- **Evidence:** direct-experimental
- **Source:** artemisinin agronomy literature
- **Confidence:** high

## Ecological and distribution

### R-art-15
- **Subject:** taxon:Artemisia_annua
- **Relationship:** DISTRIBUTED_IN
- **Object:** place:Eurasia_native_range_and_cultivation
- **Qualifiers:** native_range=temperate_Eurasia_and_parts_of_Asia; cultivated_globally
- **Evidence:** observational
- **Source:** POWO distribution
- **Confidence:** high

### R-art-16
- **Subject:** taxon:Artemisia_annua
- **Relationship:** GROWS_IN
- **Object:** habitat:temperate_and_subtropical_open_habitats
- **Qualifiers:** ecology=weed_of_disturbed_areas; drought_tolerant
- **Evidence:** observational
- **Source:** weed ecology literature
- **Confidence:** high

## Conservation and access

### R-art-17
- **Subject:** product:artemisinin
- **Relationship:** THREATENED_BY
- **Object:** process:supply_chain_vulnerabilities
- **Qualifiers:** concerns=price_volatility,_cultivation_dependence,_access_in_low-income_regions
- **Evidence:** observational
- **Source:** global health literature
- **Confidence:** medium

## Linked corpus documents

- `16_ethnobotany/` — traditional medicine, Artemisia uses
- `12_plant_biochemistry/` — terpenoid biosynthesis
- `14_agricultural_botany/` — medicinal crop cultivation
- `17_conservation/` — access to medicines, biodiversity
- `08_plant_genetics_and_genomics/` — metabolic engineering
