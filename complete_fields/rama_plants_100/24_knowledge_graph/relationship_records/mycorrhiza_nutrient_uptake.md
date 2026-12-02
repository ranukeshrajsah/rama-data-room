---
title: Relationship Records — Mycorrhizal Symbiosis and Nutrient Uptake
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: mycorrhiza_nutrient_uptake
biological_scale: organismal
document_type: dataset
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/mycorrhiza_nutrient_uptake.md
---

# Mycorrhizal Fungi and Plant Nutrient Uptake

This cluster records the core symbiotic relationships between plants and mycorrhizal fungi — arbuscular mycorrhizal (AM), ectomycorrhizal (ECM), and ericoid mycorrhizal (ERM) types — and the nutrient-exchange processes they mediate. Mycorrhizal symbiosis is among the most widespread plant–microbe interactions on Earth; most land plants (estimates ~80–90% of vascular plant species, varying by flora and habitat) can form AM associations under natural conditions.

## Symbiont types and partners

### R-myc-01
- **Subject:** process:mycorrhizal_symbiosis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:nutrient_exchange (plant↔fungus carbon-for-minerals)
- **Evidence:** direct-experimental
- **Source:** Smith & Read, *Mycorrhizal Symbiosis*; corpus `10_plant_ecology`
- **Confidence:** high

### R-myc-02
- **Subject:** microbe:Glomus (AM fungi, Glomeromycotina)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** taxon:most_land_plants (approx. 80–90% of vascular species)
- **Qualifiers:** interaction_type=mutualism; nutrient_flow=fungus→plant(minerals); carbon_flow=plant→fungus
- **Evidence:** observational + direct-experimental
- **Source:** arbuscular mycorrhiza literature; corpus `10_plant_ecology/microbiome`
- **Confidence:** high
- **Notes:** "Most land plants" is a deliberate approximation — coverage varies strongly by plant family (e.g., low in many Brassicaceae, Polygonaceae, Amaranthaceae).

### R-myc-03
- **Subject:** microbe:Rhizopogon / Amanita / Suillus (ECM basidiomycetes)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** taxon:Pinaceae, Fagaceae, Betulaceae, Salicaceae (approx.; ECM-typical families)
- **Qualifiers:** interaction_type=mutualism; sheath=ectomycorrhiza
- **Evidence:** observational
- **Source:** ectomycorrhiza literature; corpus `10_plant_ecology`
- **Confidence:** high

### R-myc-04
- **Subject:** microbe:ericoid_mycorrhizal_fungi (e.g., Rhizoscyphus, Oidiodendron)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** taxon:Ericaceae, many Epacridaceae/old-world heath relatives
- **Qualifiers:** interaction_type=mutualism; typical_habitat=acidic_organic_soils
- **Evidence:** observational
- **Source:** ericoid mycorrhiza literature
- **Confidence:** high

## Processes

### R-myc-05
- **Subject:** process:arbuscule_formation
- **Relationship:** PART_OF_PROCESS
- **Object:** process:mycorrhizal_symbiosis (AM type)
- **Evidence:** direct-experimental (microscopy + molecular)
- **Source:** Smith & Read; corpus `05_plant_cell_biology`
- **Confidence:** high

### R-myc-06
- **Subject:** structure:arbuscule
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:nutrient_exchange_surface
- **Qualifiers:** mechanism=massive_hyphal_interface; exchanged=phosphate_ammonium↔carbon
- **Evidence:** direct-experimental
- **Source:** AM ultrastructure literature
- **Confidence:** high

### R-myc-07
- **Subject:** process:mycorrhizal_symbiosis
- **Relationship:** REGULATES
- **Object:** trait:nutrient_uptake_efficiency
- **Qualifiers:** direction=positive; key_nutrients=P,N,micronutrients
- **Evidence:** direct-experimental
- **Source:** controlled experiments; corpus `07_plant_physiology` nutrient uptake
- **Confidence:** high
- **Notes:** In P-limited soils the benefit can be large; in fertile soils the mutualism can become parasitic or neutral — context dependence is well documented.

### R-myc-08
- **Subject:** signal:strigolactone
- **Relationship:** REGULATES
- **Object:** process:hyphal_branching (AM fungal recruitment)
- **Qualifiers:** direction=stimulates; context=rhizosphere signaling
- **Evidence:** direct-experimental (Akiyama et al. 2005; subsequent work)
- **Source:** strigolactone literature; corpus `12_plant_biochemistry`
- **Confidence:** high

### R-myc-09
- **Subject:** process:mycorrhizal_symbiosis
- **Relationship:** REGULATES
- **Object:** process:soil_aggregate_formation
- **Qualifiers:** mechanism=hyphal_netting + glomalin
- **Evidence:** direct-experimental
- **Source:** soil ecology literature
- **Confidence:** medium

### R-myc-10
- **Subject:** taxon:mycorrhizal-dependent-crops (e.g., maize, wheat partial, many tropical perennials)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:AM_fungi
- **Qualifiers:** context=agricultural; management_dependency=high_in_low_input_systems
- **Evidence:** observational + field trials
- **Source:** agronomy literature; corpus `14_agricultural_botany`
- **Confidence:** high

## Boundaries and caveats

### R-myc-11
- **Subject:** process:mycorrhizal_symbiosis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:carbon_sequestration (soil organic matter)
- **Evidence:** model-based-inference
- **Source:** ecosystem carbon literature; estimates vary widely
- **Confidence:** medium
- **Notes:** Contribution of mycorrhizal pathways (especially AM) to stable soil carbon is an active research area; magnitudes are uncertain.

### R-myc-12
- **Subject:** process:mycorrhizal_symbiosis
- **Relationship:** REGULATES
- **Object:** process:plant_disease_resistance
- **Qualifiers:** direction=positive_in_many_studies; exceptions_documented
- **Evidence:** direct-experimental
- **Source:** induced-systemic-resistance literature; corpus `13_plant_pathology`
- **Confidence:** medium

## Linked corpus documents

- `10_plant_ecology/` — microbiome and nutrient cycling chapters
- `07_plant_physiology/` — nutrient uptake, mycorrhizal nutrition
- `12_plant_biochemistry/` — strigolactones, signaling
- `14_agricultural_botany/` — mycorrhizal inoculants and low-input systems
