---
title: "Rama Plants Corpus (rama_plants_100)"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/README.md
document_type: index
last_reviewed: 2026-11-30
---
# Rama Plants Corpus (`rama_plants_100`)

A comprehensive, source-grounded botanical knowledge corpus covering green plants (Viridiplantae) — from molecular and cellular foundations through organismal biology, evolution, ecology, genetics, applied plant sciences, and conservation.

**Corpus ID:** `plants` · **Target scale:** ~1,000,000 words · **Format:** Markdown with standardized metadata headers.

## How to read this corpus

Every document begins with a metadata header (`title`, `domain`, `document_type`, `biological_scale`, `evidence_type`, `confidence`, `last_reviewed`, `sources`). See `00_corpus_governance/STYLE_GUIDE.md` for the authoring standard and `CORPUS_CHARTER.md` for scope, taxonomy policy, and evidence rules.

## Domain map

| Folder | Domain |
|---|---|
| `00_corpus_governance/` | Mission, taxonomy & evidence policy, style guide |
| `01_foundations_of_botany/` | What plants are, history of botany, branches of botany |
| `02_taxonomy_and_systematics/` | Classification, nomenclature, identification, phylogenetics, databases |
| `03_plant_diversity/` | Green algae, streptophyte algae, bryophytes, lycophytes, ferns, gymnosperms, angiosperms |
| `04_plant_evolution/` | Origins, terrestrialization, innovations, diversification, coevolution, paleobotany |
| `05_plant_cell_biology/` | Cell architecture, walls, cell types, signaling, metabolism |
| `06_plant_anatomy_and_morphology/` | Tissues, roots, stems, leaves, flowers, fruits, seeds, growth forms |
| `07_plant_physiology/` | Water, nutrients, photosynthesis, respiration, transport, hormones, stress |
| `08_plant_genetics_and_genomics/` | Genomes, inheritance, molecular biology, epigenetics, biotech, omics |
| `09_plant_development_and_reproduction/` | Life cycles, meristems, embryogenesis, flowering, fertilization, seeds |
| `10_plant_ecology/` | Populations, communities, interactions, microbiomes, ecosystem functions, biomes |
| `11_plant_adaptations/` | Desert, aquatic, alpine, halophyte, epiphyte, parasitic, carnivorous strategies |
| `12_plant_biochemistry/` | Primary & specialized metabolism, pigments, defense, chemical ecology |
| `13_plant_pathology/` | Fungal, bacterial, viral, oomycete diseases, nematodes, immunity, management |
| `14_agricultural_botany/` | Crop science, cereals, pulses, roots/tubers, oilseeds, fruits, vegetables, plantation, forage |
| `15_horticulture_and_forestry/` | Horticulture, floriculture, arboriculture, forestry, landscape, propagation |
| `16_ethnobotany/` | Traditional knowledge, medicinal plants, food plants, cultural uses, materials |
| `17_conservation/` | Biodiversity, threats, assessment, in situ/ex situ conservation, restoration, invasives |
| `18_plant_geography/` | Phytogeography, floristic regions, vegetation geography, elevation/climate |
| `19_regional_botany/` | Regional flora modules (Africa, Asia, Europe, Americas, Oceania, Himalaya) |
| `20_research_methods/` | Field botany, herbarium, microscopy, molecular & physiological methods, computation |
| `21_species_profiles/` | Species, genus, and family profiles (universal template in charter) |
| `22_comparative_biology/` | Cross-taxon and cross-mechanism comparisons |
| `23_glossary/` | Controlled vocabulary and definitions |
| `24_knowledge_graph/` | Entity and relationship records (graph export formats) |
| `25_datasets_and_catalogues/` | Structured taxonomic, trait, and occurrence data |
| `26_research_reviews/` | Synthesis reviews with evidence and debates |
| `27_evaluation/` | Evaluation question bank and quality metrics |
| `28_sources_and_references/` | Source registry and provenance |

## Taxonomic scope

- **Core:** Viridiplantae (Chlorophyta + Streptophyta incl. Embryophyta).
- **Context:** Archaeplastida (red algae, glaucophytes); plant-like organisms explicitly distinguished (brown algae, diatoms, cyanobacteria, fungi, lichens, slime molds).
- Authorities: APG IV (2016), PPG I (2016), POWO/WFO/IPNI as maintained backbones.

## Status

**Complete first edition: ~1.67 million words across ~1,780 documents** (verified 2026-11-30). All 28 domain areas populated. Largest collections: `21_species_profiles/` (~330k words — 200+ genus profiles, ~200 species profiles, 55 family profiles), `23_glossary/` (~47k words, 181 terms), `24_knowledge_graph/` (~50k words, ~500 assertions), `26_research_reviews/` (~76k words, 46 reviews). Evaluation infrastructure in `27_evaluation/`; see `known_limitations.md` there for documented gaps and expansion candidates.
