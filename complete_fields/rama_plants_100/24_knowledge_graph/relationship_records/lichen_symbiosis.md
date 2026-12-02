---
title: Relationship Records — Lichen Symbiosis (Fungi + Algae/Cyanobacteria)
corpus_id: plants
domain: 24_knowledge_graph
subdomain: relationship_records
topic: lichen_symbiosis
biological_scale: organismal
document_type: dataset
evidence_type: direct-experimental
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/relationship_records/lichen_symbiosis.md
---

# Lichen Symbiosis: Fungi Partnered with Photobionts

This cluster records the relationships of lichens — composite organisms formed by a fungal mycobiont (usually Ascomycota or Basidiomycota) partnering with a photobiont (green alga or cyanobacterium). Lichens are NOT plants but are included in the corpus as context because they dominate some plant habitats and are frequently confused with bryophytes. The fungal partner is not a Viridiplantae member in the plant sense; the photobiont is.

## Symbiont identity

### R-lichen-01
- **Subject:** trait:lichen_symbiosis
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:composite_organism (fungus + photobiont)
- **Qualifiers:** components=mycobiont_fungus_provides_structure_protection_and_water_uptake; photobiont_provides_carbon_via_photosynthesis
- **Evidence:** direct-experimental
- **Source:** lichen biology literature; corpus `10_plant_ecology/microbiome`
- **Confidence:** high

### R-lichen-02
- **Subject:** microbe:lichenized_fungi (mostly Ascomycota; some Basidiomycota)
- **Relationship:** SYMBIOTIC_WITH
- **Object:** microbe:green_algae (Trebouxia, Trentepohlia, etc.) or cyanobacteria (Nostoc, Scytonema)
- **Qualifiers:** interaction_type=mutualism; photobiont_types=green_algal_or_cyanobacterial_or_tripartite
- **Evidence:** direct-experimental (culturing, molecular)
- **Source:** lichen symbiont literature
- **Confidence:** high

### R-lichen-03
- **Subject:** microbe:Trebuaxia (green alga photobiont)
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:photosynthesis
- **Qualifiers:** context=inside_lichen_thallus; carbon_transferred_to_fungus
- **Evidence:** direct-experimental
- **Source:** lichen physiology literature
- **Confidence:** high

## Lichen types and ecology

### R-lichen-04
- **Subject:** trait:lichen_growth_forms
- **Relationship:** INTERACTS_WITH
- **Object:** types:crustose_foliose_fruticose_cladoniform
- **Qualifiers:** morphology=crustose(encrusting), foliose(leafy), fruticose(shrubby), cladoniform(squamulose)
- **Evidence:** observational
- **Source:** lichen morphology literature
- **Confidence:** high

### R-lichen-05
- **Subject:** taxon:lichens
- **Relationship:** GROWS_IN
- **Object:** habitat:extreme_environments (rock, bark, tundra, deserts, polar regions)
- **Qualifiers:** pioneers=among_first_colonizers_of_bare_rock; also_common_in_forests
- **Evidence:** observational
- **Source:** lichen ecology literature
- **Confidence:** high

### R-lichen-06
- **Subject:** taxon:lichens
- **Relationship:** PROVIDES_ECOSYSTEM_SERVICE
- **Object:** process:nitrogen_fixation_and_soil_formation
- **Qualifiers:** cyanobacterial_lichens_fix_N2; contribute_to_weathering_and_soil_development
- **Evidence:** direct-experimental + observational
- **Source:** lichen ecology literature
- **Confidence:** high

### R-lichen-07
- **Subject:** taxon:lichens
- **Relationship:** USED_FOR
- **Object:** use:air_quality_biomonitor
- **Qualifiers:** mechanism=sensitive_to_air_pollution_especially_SO2; historical_and_current_monitoring
- **Evidence:** observational + field studies
- **Source:** biomonitoring literature
- **Confidence:** high

### R-lichen-08
- **Subject:** taxon:lichens
- **Relationship:** USED_FOR
- **Object:** use:traditional_food_medicine_dye
- **Qualifiers:** evidence_level=traditional_use; examples=Iceland_moss,_British_soldiers'_lichens,_lichen_dyes
- **Evidence:** ethnobotanical
- **Source:** `16_ethnobotany/`
- **Confidence:** medium
- **Notes:** Lichens contain lichen acids; some uses have safety considerations.

## Symbiosis mechanics

### R-lichen-09
- **Subject:** microbe:lichenized_fungus
- **Relationship:** PERFORMS_PROCESS
- **Object:** process:protection_of_photobiont_from_desiccation_and_UV
- **Qualifiers:** mechanism=thallus_structure_shades_and_hydrates_photobiont
- **Evidence:** direct-experimental
- **Source:** lichen physiology literature
- **Confidence:** high

### R-lichen-10
- **Subject:** process:lichen_synthesis
- **Relationship:** REGULATES
- **Object:** trait:lichen_species_identity
- **Qualifiers:** concept=lichen_is_not_a_taxon_but_a_symbiotic_association; name_refers_to_fungus
- **Evidence:** taxonomic-interpretation
- **Source:** lichen taxonomy literature
- **Confidence:** high
- **Notes:** Lichen names refer to the fungal partner; a single fungus species can associate with different photobionts forming different "species."

### R-lichen-11
- **Subject:** microbe:lichenized_fungi
- **Relationship:** HAS_TRAIT
- **Object:** trait:secondary_metabolite_production
- **Qualifiers:** examples=lichen_acids,_depsides,_depsidones; function=UV_protection_and_antimicrobial
- **Evidence:** direct-experimental
- **Source:** lichen chemistry literature; corpus `12_plant_biochemistry`
- **Confidence:** high

## Relationship to plants

### R-lichen-12
- **Subject:** taxon:lichens
- **Relationship:** INTERACTS_WITH
- **Object:** taxon:plants (as epiphytes or bark-dwelling organisms)
- **Qualifiers:** association=lichen_grows_on_bark_or_rock,_not_parasitic_of_plant; some_are_parasitic_on_other_lichens
- **Evidence:** observational
- **Source:** lichen ecology literature
- **Confidence:** high
- **Notes:** Lichens are NOT parasitic on their substrate; they are independent symbiotic organisms that happen to grow on plants or rocks.

### R-lichen-13
- **Subject:** taxon:photosynthetic_plant
- **Relationship:** SISTER_TO
- **Object:** microbe:lichen_photobiont_alga
- **Qualifiers:** note=photobionts_are_green_algae_related_to_plants_but_lichen_symbiosis_is_fungus-led
- **Evidence:** comparative
- **Source:** lichen phylogenetics literature
- **Confidence:** medium

## Linked corpus documents

- `10_plant_ecology/microbiome` — symbioses and microbiomes
- `03_plant_diversity/` — green algae context
- `11_plant_adaptations/` — extremophile adaptations
- `16_ethnobotany/` — lichen uses
- `17_conservation/` — lichen sensitivity to pollution
