---
title: Corpus Coverage Matrix
corpus_id: plants
domain: 27_evaluation
subdomain: coverage_matrix
topic: coverage_matrix
document_type: dataset
biological_scale: multi
geographic_scope: global — reflects corpus-wide coverage status
evidence_type: model
confidence: medium
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/27_evaluation/coverage_matrix.md
---

This matrix tracks coverage of the Rama Plants corpus against the priority topics defined in the corpus charter. Status values:

- **empty** — no documents exist
- **scaffold** — directory structure exists but no content
- **partial** — some subdomains covered, major gaps remain
- **substantial** — most subdomains covered, some gaps
- **comprehensive** — all planned subdomains covered at target depth

Coverage is assessed at the subdomain level (directory level); per-document detail lives in each domain folder. Update this file at each evaluation cycle.

## Coverage by domain

| Domain | Folder | Docs | Status | Notes |
|---|---|---|---|---|
| Foundations of botany | `01_foundations_of_botany/` | ~37 | substantial | Branches, history, intro covered; some gaps in quantitative botany depth |
| Taxonomy & systematics | `02_taxonomy_and_systematics/` | ~37 | substantial | Classification, nomenclature, phylogenetics, ID, databases covered; APG updates need periodic refresh |
| Plant diversity | `03_plant_diversity/` | ~55 | substantial | All major lineages covered (algae → angiosperms); family-level profiles thin |
| Plant evolution | `04_plant_evolution/` | ~41 | substantial | Origins, terrestrialization, innovations, paleobotany, coevolution, speciation covered |
| Plant cell biology | `05_plant_cell_biology/` | ~37 | substantial | Architecture, walls, types, metabolism, signaling covered |
| Plant anatomy & morphology | `06_plant_anatomy_and_morphology/` | ~50 | substantial | All organ systems covered; some subtopics thin |
| Plant physiology | `07_plant_physiology/` | ~48 | substantial | Water, nutrients, photosynthesis, respiration, transport, hormones, stress covered |
| Plant genetics & genomics | `08_plant_genetics_and_genomics/` | ~49 | substantial | Genomes, inheritance, molecular biology, epigenetics, biotech, omics, popgen covered |
| Development & reproduction | `09_plant_development_and_reproduction/` | ~46 | substantial | Embryogenesis, fertilization, flowering, life cycles, meristems, pollination, seeds, senescence covered |
| Plant ecology | `10_plant_ecology/` | ~41 | substantial | Biomes, community, ecosystem functions, interactions, microbiomes, population ecology covered |
| Plant adaptations | `11_plant_adaptations/` | ~38 | substantial | Desert, aquatic, alpine, halophyte, epiphyte, parasitic, carnivorous covered |
| Plant biochemistry | `12_plant_biochemistry/` | ~29 | partial | Primary/specialized metabolism, pigments, defense, chemical ecology covered; some pathways thin |
| Plant pathology | `13_plant_pathology/` | ~35 | substantial | Fungal, bacterial, viral, oomycete, nematodes, immunity, management covered |
| Agricultural botany | `14_agricultural_botany/` | 0 | scaffold | **EMPTY** — directory structure exists, no content. Critical gap: cereals, pulses, oilseeds, fruits, vegetables, root/tuber, plantation, forage all missing |
| Horticulture & forestry | `15_horticulture_and_forestry/` | 1 | scaffold | Only `horticultural_science_overview.md`; major gap |
| Ethnobotany | `16_ethnobotany/` | 0 | scaffold | **EMPTY** — traditional knowledge, medicinal, food, materials, cultural uses all missing |
| Conservation | `17_conservation/` | 1 | scaffold | Nearly empty — biodiversity, threats, assessment, in situ/ex situ, restoration, invasives all missing |
| Plant geography | `18_plant_geography/` | 0 | scaffold | **EMPTY** — phytogeography, floristic regions, vegetation geography missing |
| Regional botany | `19_regional_botany/` | 0 | scaffold | **EMPTY** — Africa, Asia, Europe, Americas, Oceania, Himalaya all missing |
| Research methods | `20_research_methods/` | ~15 | partial | Field botany, herbarium, microscopy, molecular, physiological, computational covered; some methods thin |
| Species profiles | `21_species_profiles/` | 0 | scaffold | **EMPTY** — species/genus/family profiles not yet authored |
| Comparative biology | `22_comparative_biology/` | 0 | empty | No directory structure yet |
| Glossary | `23_glossary/` | 0 | empty | No directory structure yet — needed for controlled vocabulary |
| Knowledge graph | `24_knowledge_graph/` | 0 | empty | Planned for graph export |
| Datasets & catalogues | `25_datasets_and_catalogues/` | 0 | empty | Planned for structured data |
| Research reviews | `26_research_reviews/` | ~20 | substantial | Synthesis reviews across evolution, physiology, ecology, agriculture, conservation (this wave) |
| Evaluation | `27_evaluation/` | ~5 | substantial | Question bank, quality metrics, coverage matrix, limitations, protocol (this wave) |
| Sources & references | `28_sources_and_references/` | 0 | empty | Source registry planned |

## Priority gaps (ranked)

1. **`14_agricultural_botany/`** — entirely empty; agriculture is a core charter domain. Cereal, pulse, oilseed, fruit, vegetable, root/tuber, plantation, and forage crop profiles needed.
2. **`21_species_profiles/`** — entirely empty; species-level coverage is a charter priority.
3. **`16_ethnobotany/`** — entirely empty; traditional knowledge and medicinal plants are charter priorities.
4. **`17_conservation/`** — nearly empty; conservation is a charter priority.
5. **`18_plant_geography/` and `19_regional_botany/`** — entirely empty; phytogeography and regional floras are charter priorities.
6. **`15_horticulture_and_forestry/`** — nearly empty.
7. **`22_comparative_biology/`, `23_glossary/`, `24_knowledge_graph/`, `25_datasets_and_catalogues/`, `28_sources_and_references/`** — infrastructure domains not yet started.
8. **`12_plant_biochemistry/` and `20_research_methods/`** — partial; some subtopics thin.

## Priority topic checklist (from charter)

Priority topics that must be covered regardless of domain folder:

- [ ] Photosynthesis (C3, C4, CAM) — covered in `07_plant_physiology/` and `26_research_reviews/`
- [ ] Plant–microbe interactions — covered in `10_plant_ecology/plant_microbiomes/` and reviews
- [ ] Domestication and crop evolution — covered in `26_research_reviews/domestication_review.md`; crop profiles missing in `14_agricultural_botany/`
- [ ] Pollination biology — covered in `09_plant_development_and_reproduction/pollination/` and reviews
- [ ] Plant secondary metabolism — covered in `12_plant_biochemistry/specialized_metabolism/`; review pending
- [ ] Plant immunity — covered in `13_plant_pathology/plant_immunity/` and `26_research_reviews/plant_immune_system_review.md`
- [ ] Invasive plants — covered in `26_research_reviews/invasive_plant_ecology_review.md`; dedicated conservation docs missing
- [ ] Conservation genomics — covered in `26_research_reviews/plant_conservation_genomics_review.md`
- [ ] Climate change and vegetation — **gap** — no dedicated documents yet
- [ ] Tropical plant diversity — **gap** — no dedicated synthesis yet
- [ ] Ethnobotany and traditional knowledge — **gap** — `16_ethnobotany/` empty

## How to update

After each authoring wave: (1) count documents per domain; (2) update status values; (3) update the priority checklist; (4) record the date and wave identifier in the `last_reviewed` field and in the change log below.

### Change log

- 2026-11-30 — Initial matrix created. Domains 01–13, 20 substantially covered; 15, 17 scaffold; 14, 16, 18, 19, 21 scaffold-empty; 22–25, 28 empty. Reviews wave (26) and evaluation wave (27) added.

## References

- APG IV (2016). An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants. *Botanical Journal of the Linnean Society*, 181, 1–20.
- PPG I (2016). A community-derived classification for extant lycophytes and ferns. *Journal of Systematics and Evolution*, 54, 563–603.
- Chase, M. W. & Reveal, J. L. (2009). A phylogenetic classification of the land plants to accompany APG III. *Botanical Journal of the Linnean Society*, 161, 122–127.
