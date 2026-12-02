---
title: Relationship Records — C4 Photosynthesis in Grasses (Poaceae)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: c4_photosynthesis_grasses
biological_scale: cellular
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/c4_photosynthesis_grasses.md
---

# C4 Photosynthesis in the Grass Family

This cluster records the evolutionary, anatomical, and physiological assertions linking C4 photosynthesis to the grass family (Poaceae, order Poales, APG IV) and to the broader eudicot/magnoliid C4 lineages. C4 photosynthesis is a convergently evolved CO2-concentrating mechanism with major ecological and agronomic significance; it arose independently at least 20–60+ times across land plants (estimates vary with phylogenetic method), with grasses contributing the most economically important C4 crops.

## Photosynthetic pathway traits

### R-c4-01
- **Subject:** process:C4_photosynthesis
- **Relationship:** PART_OF_PROCESS
- **Object:** process:CO2_concentration (Kranz anatomy + C4 cycle)
- **Evidence:** direct-experimental
- **Source:** Hatch & Slack C4 pathway literature; corpus `07_plant_physiology/photosynthesis`
- **Confidence:** high

### R-c4-02
- **Subject:** taxon:Poaceae (subfamily Panicoideae, Chloridoideae, Arundinoideae portions)
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=C4_or_C3_C4_intermediate_or_C3; note=C4 evolved multiple times within family; not all Poaceae are C4
- **Evidence:** comparative (phylogenetic + physiological surveys)
- **Source:** Grass Phylogeny Working Group; C4 evolution literature (Christin et al.)
- **Confidence:** high
- **Notes:** C4 grasses dominate warm tropical grasslands; the grass-level statement is a distribution claim, not universality.

### R-c4-03
- **Subject:** structure:Kranz_anatomy
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:C4_CO2_pump
- **Qualifiers:** anatomy=two_cell_types (mesophyll + bundle sheath); C4_acid=aspartate_or_malatate (subtype dependent)
- **Evidence:** direct-experimental (anatomy + isotope + enzyme assays)
- **Source:** C4 anatomy literature; corpus `06_plant_anatomy_and_morphology`
- **Confidence:** high

### R-c4-04
- **Subject:** structure:bundle_sheath
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:Calvin_cycle (RuBisCO carboxylation)
- **Qualifiers:** spatial_separation=CO2 fixation (mesophyll PEPcase) vs. Calvin cycle (bundle sheath RuBisCO)
- **Evidence:** direct-experimental
- **Source:** C4 biochemistry literature
- **Confidence:** high

## Molecular machinery

### R-c4-05
- **Subject:** gene:PEPC (phosphoenolpyruvate carboxylase)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:C4_photosynthesis
- **Qualifiers:** role=initial_CO2_fixation_in_mesophyll
- **Evidence:** direct-experimental
- **Source:** C4 enzymology literature
- **Confidence:** high

### R-c4-06
- **Subject:** protein:NADP_ME / NAD_ME (malic enzymes)
- **Relationship:** PART_OF_PROCESS
- **Object:** process:C4_photosynthesis
- **Qualifiers:** subtypes=NADP-ME vs NAD-ME vs PEPCK depending on lineage
- **Evidence:** direct-experimental
- **Source:** C4 subtype literature
- **Confidence:** high

### R-c4-07
- **Subject:** trait:C4_evolution
- **Relationship:** HAS_TRAIT
- **Object:** taxon:Poaceae
- **Qualifiers:** count=multiple_independent_origins; mechanism=convergent_recruitment_of_C3_genes
- **Evidence:** comparative (phylogenetic reconstructions)
- **Source:** Grass Phylogeny Working Group 2012; Christin et al. reviews
- **Confidence:** high

## Crops and ecology

### R-c4-08
- **Subject:** crop:Zea_mays (maize)
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=NADP-ME_C4
- **Evidence:** direct-experimental
- **Source:** crop physiology; see `crop_species_catalogue.md`
- **Confidence:** high

### R-c4-09
- **Subject:** crop:Sorghum_bicolor (sorghum)
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=NADP-ME_C4
- **Evidence:** direct-experimental
- **Source:** crop physiology
- **Confidence:** high

### R-c4-10
- **Subject:** crop:Saccharum_officinarum (sugarcane)
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=C4 (predominantly NADP-ME subtype)
- **Evidence:** direct-experimental
- **Source:** crop physiology
- **Confidence:** high

### R-c4-11
- **Subject:** trait:C4_photosynthesis
- **Relationship:** REGULATES
- **Object:** process:water_use_efficiency
- **Qualifiers:** direction=positive; mechanism=lower_stomatal_conductance_for_same_C_gain
- **Evidence:** direct-experimental
- **Source:** C4 physiology literature
- **Confidence:** high

### R-c4-12
- **Subject:** trait:C4_photosynthesis
- **Relationship:** REGULATES
- **Object:** process:photosynthetic_rate (at high temperature / low CO2)
- **Qualifiers:** advantage_context=hot_dry_high_light; disadvantage_context=cool_shaded
- **Evidence:** direct-experimental
- **Source:** C3-vs-C4 comparative literature
- **Confidence:** high

### R-c4-13
- **Subject:** process:C4_photosynthesis
- **Relationship:** REGULATES
- **Object:** process:grassland_productivity (warm ecosystems)
- **Qualifiers:** context=tropical_and_subtropical_grasslands; savanna_dominance
- **Evidence:** observational + modeling
- **Source:** ecosystem ecology literature; corpus `10_plant_ecology`
- **Confidence:** medium-high
- **Notes:** C4 grasses dominate warm grasslands (~large fraction of grassland biomass in tropical/subtropical systems); precise fractions vary by biome map.

### R-c4-14
- **Subject:** taxon:C4_non_grass_lineages (e.g., Amaranthaceae, Chenopodiaceae s.l., Cyperaceae portions, Caryophyllales)
- **Relationship:** HAS_TRAIT
- **Object:** trait:photosynthesis_type
- **Qualifiers:** value=C4; note=convergent evolution outside Poaceae
- **Evidence:** comparative
- **Source:** C4 phylogenetics literature
- **Confidence:** high

### R-c4-15
- **Subject:** process:C4_engineering
- **Relationship:** PART_OF_PROCESS
- **Object:** process:crop_improvement (attempts to engineer C4 into C3 rice)
- **Evidence:** direct-experimental (proof-of-concept stages)
- **Source:** C4 Rice Consortium literature
- **Confidence:** medium
- **Notes:** Engineering C4 into rice remains incomplete as of the literature through mid-2020s; do not assert as achieved.

## Linked corpus documents

- `07_plant_physiology/photosynthesis_overview.md` and C3/C4/CAM subdocuments
- `06_plant_anatomy_and_morphology/` — Kranz anatomy
- `14_agricultural_botany/` — maize, sorghum, sugarcane, millet profiles
- `04_plant_evolution/` — convergent evolution of photosynthetic pathways
