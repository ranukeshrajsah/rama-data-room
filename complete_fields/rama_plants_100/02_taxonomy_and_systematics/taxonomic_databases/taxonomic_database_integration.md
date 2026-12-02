---
title: Integrating Taxonomic Databases — Backbone Taxonomies and Cross-Database Mapping
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: taxonomic_databases
topic: taxonomic_database_integration
document_type: method
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/taxonomic_databases/taxonomic_database_integration.md
---

**Taxonomic database integration** is the process of reconciling names, classifications, and data across multiple databases that may use different taxonomic backbones, name authorities, and data standards. Because POWO, WFO, IPNI, GBIF, Tropicos, The Plant List, and regional databases each maintain their own taxonomic treatments, integrating their data requires mapping synonyms, resolving conflicts, and choosing an authoritative backbone. This document describes integration strategies, backbone taxonomies, and practical workflows; see `powo_wfo_ipni_overview.md`, `gbif_and_occurrence_data.md`, `plant_trait_databases.md`, and `nomenclatural_change_management.md`.

## The Problem of Multiple Taxonomies

Different databases use different taxonomic backbones — hierarchical classifications that determine which names are accepted and how taxa are grouped:

- **POWO**: based on the latest phylogenetic classifications (APG IV for angiosperms, PPG I for ferns) and family-level treatments.
- **WFO**: collaborative backbone with contributions from multiple institutions.
- **GBIF backbone**: periodically updated, may differ from POWO/WFO.
- **Tropicos** (Missouri Botanical Garden): based on regional and family treatments.
- **The Plant List**: an older database now absorbed into POWO.
- **Regional databases**: national and regional floras may use different circumscriptions.

These backbones can disagree on:

- **Accepted names**: which name is correct for a species.
- **Generic circumscriptions**: which species belong to which genus.
- **Family and order placement**: higher-level classification.
- **Infraspecific taxa**: whether subspecies or varieties are recognized.

## Backbone Taxonomies

A **backbone taxonomy** is a hierarchical classification used to organize and standardize names across a database. Key backbones for plants:

- **APG IV** (2016): the current classification of angiosperms — 64 orders, 416 families.
- **PPG I** (2016): the classification of ferns and lycophytes.
- **Chase & Reveal**: gymnosperm classification.
- **Algae classifications**: various systems for green algae, red algae, and other algal groups.
- **Bryophyte classifications**: recent classifications of mosses, liverworts, and hornworts.

For this corpus, the backbone follows APG IV for angiosperms, PPG I for ferns, and the latest algal classifications; POWO/WFO provide the name backbone.

## Integration Strategies

### Name Mapping

Map names across databases using:

- **IPNI**: the authoritative index of published names — use IPNI to verify publication and trace basionyms.
- **Synonym lists**: POWO and WFO provide synonymies; use them to map names to accepted names.
- **Basionym tracking**: IPNI's basionym links connect original names to combinations.
- **Cross-references**: databases often provide cross-references to each other (e.g. GBIF taxon keys link to POWO names).

### Conflict Resolution

When databases disagree:

- **Choose an authoritative source**: for this corpus, POWO/WFO are authoritative for accepted names; IPNI for publication details.
- **Document the conflict**: note which databases disagree and which treatment is adopted.
- **Regional variation**: where regional floras differ, note the regional treatment.
- **Temporal versioning**: record which version of each database was used and when.

### Data Integration

Combine data from multiple sources:

- **Occurrence + traits**: link GBIF occurrence records to TRY trait data via species names.
- **Occurrence + phylogeny**: link occurrence data to phylogenetic trees for evolutionary analysis.
- **Names + literature**: link names to publications via IPNI and bibliographic databases.
- **Specimens + images**: link herbarium specimens to images and molecular data.

## Practical Workflows

### For Identification

1. **Verify the name**: check POWO/WFO for the accepted name and synonyms.
2. **Check publication**: verify on IPNI that the name is validly published.
3. **Check distribution**: use GBIF or POWO distribution data.
4. **Check traits**: use TRY or other trait databases for ecological context.
5. **Document sources**: record which databases were consulted and when.

### For Database Development

1. **Choose a backbone**: select an authoritative taxonomy (e.g. POWO/WFO).
2. **Map all names**: create crosswalks between database names and backbone names.
3. **Resolve conflicts**: document and resolve disagreements.
4. **Version control**: track updates and maintain historical versions.
5. **Quality control**: validate data against source databases.

## Tools and Resources

- **GBIF Backbone Taxonomy**: provides a unified taxonomy for occurrence data.
- **Catalogue of Life**: aggregates species lists from multiple sources.
- **World Register of Marine Species (WoRMS)**: for marine organisms.
- **IPNI**: authoritative name index.
- **POWO/WFO APIs**: programmatic access to names and taxonomy.
- **R packages**: `rgbif`, `taxize`, `rotl` for integrating taxonomic data.

## Challenges

- **Name instability**: names change as taxonomy is revised; databases must be updated.
- **Incomplete coverage**: some groups remain poorly treated; data gaps persist.
- **Conflicting classifications**: different authorities may disagree; users must choose.
- **Data quality**: occurrence data, trait data, and literature data vary in quality.
- **Scalability**: integrating millions of records requires automated workflows and quality control.

## Practical Integration Workflow

A practical workflow for integrating taxonomic data:

1. **Choose a backbone**: select an authoritative taxonomy (e.g. POWO/WFO for accepted names).
2. **Map all names**: create crosswalks between database names and backbone names using IPNI and synonym lists.
3. **Resolve conflicts**: document and resolve disagreements between databases.
4. **Integrate data**: combine occurrence, trait, and phylogenetic data via species names.
5. **Version control**: track updates and maintain historical versions.
6. **Quality control**: validate data against source databases and flag issues.

## Integration Challenges in Detail

Integrating taxonomic databases presents several challenges:

- **Name instability**: names change as taxonomy is revised; databases must be updated.
- **Conflicting classifications**: different authorities may disagree; users must choose.
- **Incomplete coverage**: some groups remain poorly treated; data gaps persist.
- **Data quality**: occurrence data, trait data, and literature data vary in quality.
- **Scalability**: integrating millions of records requires automated workflows.

These challenges require careful quality control and documentation; automated pipelines help but cannot replace expert review.

## Integration in Practice

Taxonomic database integration is used in many contexts:

- **Biodiversity informatics**: integrating occurrence, trait, and phylogenetic data.
- **Conservation**: combining distribution and trait data for conservation prioritization.
- **Ecology**: linking traits to distributions for species distribution modeling.
- **Education**: providing unified access to taxonomic data.
- **Policy**: informing conservation and management decisions.

Integration requires careful quality control and documentation; it is essential for modern biodiversity science.

## Integration Tools and Resources

Tools for integrating taxonomic data include:

- **GBIF Backbone Taxonomy**: unified taxonomy for occurrence data.
- **Catalogue of Life**: species lists from multiple sources.
- **IPNI**: authoritative name index.
- **POWO/WFO APIs**: programmatic access to names and taxonomy.
- **R packages**: `rgbif`, `taxize`, `rotl` for data integration.

Integration tools enable automated workflows; they are essential for large-scale biodiversity informatics.

## References

- GBIF Secretariat. "GBIF Backbone Taxonomy." gbif.org.
- Kattge, J., et al. "TRY – a global database of plant traits." *Global Change Biology* 17(9): 2905–2935, 2011.
- Chamberlain, S., et al. "RGBIF: An R interface for the Global Biodiversity Information Facility API." *PLoS ONE* 13(11): e0203783, 2018.
- Fegraus, E., et al. "The Open Tree of Life: a phylogenetically curated taxonomy." *Methods in Ecology and Evolution* 6(9): 1115–1123, 2015.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
