---
title: POWO, WFO, and IPNI — The Core Botanical Name Databases
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: taxonomic_databases
topic: powo_wfo_ipni_overview
document_type: dataset
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/taxonomic_databases/powo_wfo_ipni_overview.md
---

Three databases form the backbone of global botanical nomenclature: **Plants of the World Online** (POWO, maintained by Kew), the **World Flora Online** (WFO), and the **International Plant Names Index** (IPNI). POWO and WFO provide accepted names and synonymies; IPNI provides the comprehensive index of all published names. Together they resolve the enormous synonymy of plant nomenclature and provide the authoritative backbone for this corpus. This document describes each database's scope, content, and relationship; see `gbif_and_occurrence_data.md`, `plant_trait_databases.md`, and `taxonomic_database_integration.md`.

## Plants of the World Online (POWO)

**POWO** (powo.science.kew.org) is maintained by the Royal Botanic Gardens, Kew, and provides:

- **Accepted names**: the currently accepted name for each species, based on the latest taxonomic treatments.
- **Synonymies**: complete lists of synonyms for each accepted name, including nomenclatural and taxonomic synonyms.
- **Distribution data**: native and introduced ranges, often with TDWG botanical regions.
- **Taxonomic backbone**: family and genus classifications based on phylogenetic analyses (APG IV for angiosperms, PPG I for ferns).
- **Images and descriptions**: where available, specimen images, descriptions, and interactive keys.

POWO is the primary source for accepted plant names in this corpus. It is updated continuously and provides an API for programmatic access. Its data derive from the **World Checklist of Selected Plant Families** and **World Checklist of Vascular Plants** projects.

## World Flora Online (WFO)

**WFO** (worldfloraonline.org) is a collaborative project involving multiple institutions (Kew, Missouri Botanical Garden, New York Botanical Garden, and others) that provides:

- **World Flora**: an online flora of all known plant species, organized by family and genus.
- **Accepted names and synonymies**: similar to POWO but based on the collaborative WFO backbone.
- **Descriptions and keys**: detailed descriptions, identification keys, and illustrations for many groups.
- **Regional treatments**: flora treatments for specific regions and families.

WFO and POWO share much of their backbone data but differ in presentation and some treatments; WFO emphasizes descriptive floristic content, POWO emphasizes nomenclatural and distributional data.

## International Plant Names Index (IPNI)

**IPNI** (ipni.org) is a collaborative project of Kew, Harvard University Herbaria, and the Australian National Herbarium that provides:

- **Comprehensive name index**: all published plant names — validly published, illegitimate, and rejected — with author citations, publication details, and types.
- **No taxonomic judgments**: IPNI does not decide which name is accepted; it records all names impartially.
- **Basionym tracking**: links basionyms to combinations, enabling synonymy reconstruction.
- **Typification data**: records holotypes, lectotypes, neotypes, and other type designations.
- **Author abbreviations**: the standard list of author abbreviations (*Authors of Plant Names*).

IPNI is the authoritative source for whether a name was validly published and for tracing name history; POWO and WFO use IPNI data to build their accepted-name lists.

## How the Three Databases Work Together

- **IPNI** records all names; **POWO/WFO** select the accepted name for each taxon.
- **POWO** provides distribution and nomenclatural data; **WFO** provides descriptive and identification content.
- **Cross-referencing**: all three link to each other; IPNI names link to POWO/WFO accepted names where applicable.
- **Updates**: IPNI is updated as names are published; POWO/WFO are updated as taxonomic treatments are revised.

## Using the Databases

For identification and nomenclature:

- **Check acceptance**: verify the accepted name on POWO or WFO.
- **Check publication**: verify a name's validity on IPNI.
- **Trace synonymy**: use IPNI's basionym links or POWO's synonym lists.
- **Check distribution**: use POWO's distribution data or GBIF occurrence records.
- **Check types**: use IPNI's typification records.

## Limitations

- **Coverage**: IPNI covers published names but not all taxa have been revised; POWO/WFO cover accepted names but some groups remain incompletely treated.
- **Lag time**: newly published names may take time to appear in POWO/WFO.
- **Conflicting treatments**: different databases or treatments may disagree on acceptance; regional floras may differ.
- **Non-vascular plants**: IPNI covers algae and fungi but with less completeness than vascular plants.

## API Access and Programmatic Use

All three databases provide APIs for programmatic access:

- **POWO API**: provides accepted names, synonyms, distributions, and images — the primary source for this corpus.
- **WFO API**: provides descriptions, keys, and nomenclatural data.
- **IPNI API**: provides name records, author citations, publications, and types.

These APIs enable automated integration of taxonomic data into databases, pipelines, and applications — essential for large-scale biodiversity informatics.

## Database Coverage and Gaps

The three databases have different coverage:

- **IPNI**: comprehensive name index — covers all published names but does not decide which is accepted.
- **POWO**: accepted names and synonymies for vascular plants — based on latest treatments.
- **WFO**: accepted names and descriptive content — collaborative project.

Coverage gaps exist for poorly studied groups, recently published names, and non-vascular plants; users should check multiple databases for comprehensive coverage.

## The Three Databases in Practice

The three databases serve different purposes:

- **IPNI**: authoritative name index — use for publication details, author citations, and types.
- **POWO**: accepted names and distributions — use for nomenclature and distribution data.
- **WFO**: descriptive content and keys — use for identification and descriptive information.

Together they provide comprehensive coverage of plant nomenclature and taxonomy; users should consult all three for complete information.

## Database Governance and Updates

The three databases are governed by different institutions:

- **IPNI**: governed by Kew, Harvard University Herbaria, and the Australian National Herbarium.
- **POWO**: maintained by Kew.
- **WFO**: collaborative project involving multiple institutions.

Updates are continuous; users should check the database version and date when citing data.

## Database Updates and Versioning

Databases are updated continuously:

- **IPNI**: updated as names are published.
- **POWO/WFO**: updated as taxonomic treatments are revised.
- **GBIF**: backbone taxonomy updated periodically.

Users should record the database version and date when citing data; names and classifications change over time.

## References

- Kirk, P. M., et al. "Index Fungorum." *MycoKeys* 38: 1–2, 2018.
- Hassler, M. "World Ferns." worldplants.de (integrated into WFO/POWO).
- Govaerts, R., et al. "World Checklist of Selected Plant Families." Kew Science, Royal Botanic Gardens, Kew.
- WFO Plant List. worldfloraonline.org.
- Plants of the World Online. powo.science.kew.org.
- International Plant Names Index. ipni.org.
