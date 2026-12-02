---
title: GBIF and Biodiversity Occurrence Data
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: taxonomic_databases
topic: gbif_and_occurrence_data
document_type: dataset
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/taxonomic_databases/gbif_and_occurrence_data.md
---

**GBIF** (Global Biodiversity Information Facility) is the world's largest aggregator of biodiversity occurrence data — records of where and when organisms have been observed, collected, or recorded. For plants, GBIF provides occurrence records from herbarium specimens, field observations, citizen science, and other sources, linked to taxonomic names through backbone taxonomies. GBIF data are essential for distribution mapping, ecological analysis, conservation assessment, and understanding plant diversity patterns. This document describes GBIF's structure, data types, and applications; see `powo_wfo_ipni_overview.md`, `plant_trait_databases.md`, and `taxonomic_database_integration.md`.

## GBIF Structure

GBIF aggregates data from **publishing institutions** — herbaria, museums, universities, government agencies, and citizen science projects — into a unified portal. Each record includes:

- **Occurrence data**: species name, occurrence ID, event date, location (coordinates, locality description), basis of record (preserved specimen, human observation, machine observation).
- **Specimen data**: herbarium accession number, collector, collection number, preparation type.
- **Taxonomic data**: scientific name, taxon key (GBIF's internal ID), taxonomic rank, accepted name.
- **Metadata**: dataset publisher, dataset title, data license, citation information.
- **Extensions**: additional data such as measurements, images, DNA sequences, and environmental variables.

## Data Types

- **Preserved specimens**: herbarium sheets digitized with label data — the most authoritative source for historical distributions.
- **Human observations**: field observations by researchers, naturalists, or citizen scientists — may lack voucher specimens.
- **Machine observations**: automated records from camera traps, acoustic monitors, or environmental DNA — increasingly used for plants.
- **Literature records**: published distribution records digitized from floras, checklists, and monographs.

## Backbone Taxonomy

GBIF uses a **backbone taxonomy** — a hierarchical classification that maps all names to accepted taxa. The backbone is periodically updated and may differ from POWO, WFO, or other authorities; users must check which backbone version was used. GBIF also provides **species pages** linking occurrence data, taxonomy, and literature.

## Uses of GBIF Data

### Distribution Mapping

GBIF occurrence records are used to map species distributions — essential for:

- **Conservation assessment**: determining range size, habitat specificity, and threat status.
- **Invasive species monitoring**: tracking introductions and spread.
- **Climate change studies**: tracking range shifts over time.
- **Biogeography**: understanding historical and ecological factors shaping distributions.

### Ecological Analysis

- **Species distribution modeling**: predicting distributions from occurrence data and environmental variables.
- **Community ecology**: analyzing species co-occurrence and community composition.
- **Functional ecology**: linking occurrence data to trait databases (see `plant_trait_databases.md`).

### Taxonomic Research

- **Specimen discovery**: finding specimens of rare or poorly known species.
- **Type specimen location**: identifying where type specimens are held.
- **Nomenclatural verification**: checking publication details and types.

### Education and Outreach

- **Citizen science**: platforms like iNaturalist contribute occurrence data to GBIF.
- **Public engagement**: GBIF provides open access to biodiversity data for education and research.

## Data Quality and Limitations

GBIF data quality varies by source:

- **Georeferencing errors**: coordinates may be inaccurate, especially for old specimens or vague localities.
- **Identification errors**: specimens may be misidentified; observations may lack vouchers.
- **Temporal bias**: collection effort varies over time and across regions.
- **Spatial bias**: well-collected regions (Europe, North America) dominate; tropical and remote areas are under-sampled.
- **Taxonomic lag**: names may be outdated relative to current taxonomy.

GBIF provides data quality flags and tools for filtering; users should assess data quality before analysis.

## Accessing GBIF Data

- **GBIF Portal** (gbif.org): search and download occurrence data.
- **GBIF API**: programmatic access to occurrence data and metadata.
- **R package `rgbif`**: R interface for GBIF data.
- **Python package `pygbif`**: Python interface.
- **GBIF data tools**: download tools, occurrence download API, and data visualization tools.

## GBIF Data Quality Tools

GBIF provides tools for assessing and filtering data quality:

- **Data quality flags**: records are flagged for issues like missing coordinates, invalid dates, or taxonomic problems.
- **Occurrence download API**: allows filtering by data quality, basis of record, and other criteria.
- **GBIF data tools**: visualization and analysis tools for occurrence data.
- **Publisher feedback**: data publishers can be contacted to correct errors.

Users should always assess data quality before analysis — GBIF data are a valuable resource but require critical evaluation.

## GBIF and Other Biodiversity Databases

GBIF is part of a larger biodiversity data ecosystem:

- **iDigBio**: North American herbarium and museum specimen aggregator.
- **GBIF**: global aggregator of all biodiversity data.
- **Catalogue of Life**: species lists from multiple sources.
- **WoRMS**: marine organisms.
- **AlgaeBase**: algal taxonomy and nomenclature.
- **MycoBank**: fungal nomenclature.

These databases complement GBIF; users should consult multiple sources for comprehensive coverage.

## GBIF in Practice

GBIF is used in many contexts:

- **Species distribution modeling**: predicting distributions from occurrence data.
- **Conservation assessment**: determining range size and threat status.
- **Ecological analysis**: analyzing community composition and species co-occurrence.
- **Citizen science**: platforms like iNaturalist contribute data to GBIF.
- **Education**: public access to biodiversity data.

GBIF is the world's largest biodiversity data aggregator; it is essential for modern biodiversity science.

## GBIF Data Types in Detail

GBIF occurrence records include:

- **Preserved specimens**: herbarium sheets with label data.
- **Human observations**: field observations by researchers or citizen scientists.
- **Machine observations**: automated records from camera traps or environmental DNA.
- **Literature records**: published distribution records digitized from floras.

Each record type has different reliability; users should assess data quality before analysis.

## GBIF and Citizen Science

GBIF integrates citizen science data:

- **iNaturalist**: observations contribute to GBIF.
- **eBird**: bird observations (though not plants).
- **Other platforms**: various citizen science projects contribute data.

Citizen science expands GBIF coverage; it provides data from areas and times not covered by professional collectors.

## References

- GBIF Secretariat. "GBIF: Global Biodiversity Information Facility." gbif.org.
- Meyer, C., et al. "The Global Biodiversity Information Facility: Sharing biodiversity data promotes science and conservation." *Bioscience* 71(11): 1164–1168, 2021.
- iDigBio. "Integrated Digitized Biocollections." idigbio.org.
- iNaturalist. inaturalist.org.
