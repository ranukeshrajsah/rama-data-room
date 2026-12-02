---
title: Known Limitations and Gaps
corpus_id: plants
domain: 27_evaluation
subdomain: known_limitations
topic: known_limitations
document_type: review
biological_scale: multi
geographic_scope: global — reflects corpus-wide status
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/27_evaluation/known_limitations.md
---

This document honestly records the known gaps, thin domains, uncertainties, and planned expansions of the Rama Plants corpus. It is updated at each evaluation cycle and should be read alongside `coverage_matrix.md` (which tracks structural coverage) — this file tracks *quality* and *substance* gaps that the coverage matrix cannot capture.

## Structural gaps (empty domains)

These domains have directory scaffolding but no content, or no scaffolding at all. They are the largest gaps in the corpus.

| Domain | Status | Impact |
|---|---|---|
| `14_agricultural_botany/` | Scaffold, empty | **Critical.** No crop profiles, no agronomy, no breeding content. The corpus cannot answer basic questions about major crops. |
| `21_species_profiles/` | Scaffold, empty | **Critical.** No species/genus/family profiles — the most-requested content type for a plant corpus. |
| `16_ethnobotany/` | Scaffold, empty | **High.** No traditional knowledge, medicinal plants, or cultural use documentation. Evidence-level distinctions (traditional vs. clinical) cannot be demonstrated. |
| `17_conservation/` | Near-empty | **High.** Conservation biology, threats, and management are charter priorities but almost absent. |
| `18_plant_geography/` | Scaffold, empty | **High.** No phytogeography, floristic regions, or vegetation geography. |
| `19_regional_botany/` | Scaffold, empty | **High.** No regional flora modules (Africa, Asia, Europe, Americas, Oceania, Himalaya). |
| `15_horticulture_and_forestry/` | Near-empty | **Medium.** Only one overview document. |
| `22_comparative_biology/` | No structure | **Medium.** Cross-taxon comparisons not yet authored. |
| `23_glossary/` | No structure | **Medium.** No controlled vocabulary; term consistency relies on author discipline. |
| `24_knowledge_graph/` | No structure | **Low-medium.** Planned infrastructure. |
| `25_datasets_and_catalogues/` | No structure | **Low-medium.** Planned structured data. |
| `28_sources_and_references/` | No structure | **Medium.** No centralized source registry; citations are per-document only. |

## Depth gaps (covered but thin)

These domains have documents but insufficient depth for the corpus's stated goals:

- **`12_plant_biochemistry/`** — specialized metabolism coverage is broad but shallow; many pathway-specific documents are stubs or missing (e.g., detailed alkaloid, terpenoid, and phenylpropanoid pathways).
- **`20_research_methods/`** — computational methods are covered, but field physiology protocols, statistical methods for ecology, and herbarium digitization workflows are thin.
- **`10_plant_ecology/`** — ecosystem function and community ecology are covered, but quantitative food-web, nutrient-cycling, and biogeochemical cycling content is thin.
- **`08_plant_genetics_and_genomics/`** — genomics breadth is good, but population genomics of non-model species and conservation genomics applications are thin.
- **`04_plant_evolution/`** — deep-time evolution is well covered, but recent (Quaternary) evolution and contemporary evolution are thin.

## Evidence-quality gaps

- **Traditional knowledge** — `16_ethnobotany/` is empty, so the corpus cannot currently demonstrate its evidence-level distinctions (traditional use vs. preclinical vs. clinical). This is a charter requirement.
- **Contested claims** — reviews hedge appropriately, but some mechanism documents may present single-hypothesis explanations where genuine debate exists. Spot audits needed.
- **Citation verification** — references are real and verifiable in spot checks, but no systematic citation audit has been run yet; `28_sources_and_references/` is empty so there is no centralized registry.
- **Taxonomic currency** — APG IV (2016) is the backbone; family circumscriptions may have changed since. No systematic update protocol exists yet.

## Uncertainty and known-unknowns

- **Angiosperm origin** — the corpus correctly presents this as debated, but the fossil record is genuinely incomplete; some "consensus" positions (e.g., Amborella as sister to all angiosperms) could be revised by new fossils.
- **Climate change projections** — vegetation-climate projections are model-dependent and uncertain; the corpus should hedge all quantitative projections.
- **Microbiome function** — most plant microbiome content is necessarily provisional; functional annotation of uncultured microbes is incomplete.
- **Domestication details** — many domestication dates and centers are contested; the corpus should present ranges, not point estimates.

## Planned expansions (priority order)

1. **Species profiles wave** — author species/genus/family profiles for major crops, model organisms, and ecologically important species.
2. **Agricultural botany wave** — crop profiles, breeding, pathology of crops, agronomy.
3. **Ethnobotany wave** — traditional knowledge with strict evidence-level tagging.
4. **Conservation wave** — threats, assessment, in situ/ex situ, restoration, invasives.
5. **Regional botany wave** — flora modules for each region.
6. **Infrastructure wave** — glossary, knowledge graph, datasets, source registry.
7. **Comparative biology wave** — cross-taxon and cross-mechanism syntheses.

## How to report new limitations

When a gap is discovered during authoring or evaluation: (1) verify it is real (not just a retrieval failure); (2) add it to the appropriate section above; (3) if it affects answer quality, note the affected question-bank items; (4) update `last_reviewed`.

## References

- APG IV (2016). An update of the Angiosperm Phylogeny Group classification. *Botanical Journal of the Linnean Society*, 181, 1–20.
- POWO (2024). Plants of the World Online. Kew Science. https://powo.science.kew.org
- WFO (2024). World Flora Online. https://www.worldfloraonline.org
