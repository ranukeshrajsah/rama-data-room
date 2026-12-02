---
title: Catalogue of Life, GBIF, and Taxonomic Databases
corpus_id: animals
domain: 32_datasets_and_catalogues
subdomain: catalogues
topic: taxonomic-databases
document_type: dataset
biological_scale: multi
geographic_scope: global
evidence_type: taxonomy
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/32_datasets_and_catalogues/catalogue_of_life_and_gbif.md
---

# Catalogue of Life, GBIF, and Taxonomic Databases

Taxonomic databases are the backbone of zoological nomenclature and biodiversity informatics. They provide authoritative names, synonyms, classifications, and identifiers that enable data integration across studies. This document describes the major databases used in zoology.

## Catalogue of Life (CoL)

The Catalogue of Life is the global index of species names, aiming to provide a comprehensive, authoritative list of all known species. It is a partnership of taxonomic databases and expert networks.

- **Scope**: all domains of life (animals, plants, fungi, microorganisms).
- **Content**: accepted names, synonyms, classifications, authors, and references.
- **Structure**: hierarchical classification from kingdom to species; includes subspecies and infraspecific taxa.
- **Access**: free web interface and API; downloadable datasets.
- **Identifiers**: each species has a unique identifier (e.g., `col:...`); names are linked to sources.
- **Updates**: annual releases; continuously updated.
- **Use**: standardizing species names, resolving synonyms, linking to other databases.

## GBIF Backbone Taxonomy

The GBIF Backbone Taxonomy is a unified taxonomic backbone that integrates names from multiple sources (CoL, ITIS, WoRMS, etc.) into a single, consistent classification.

- **Scope**: all organisms with GBIF occurrence data.
- **Content**: accepted names, synonyms, classifications, and identifiers.
- **Identifiers**: GBIF taxon keys (stable numeric identifiers).
- **Use**: linking occurrence records to species; providing a standard taxonomy for GBIF data.
- **Resolution**: GBIF resolves name variants and synonyms to backbone taxa.
- **Updates**: continuous; backbone is updated as new data are incorporated.

## ITIS (Integrated Taxonomic Information System)

ITIS is a partnership of US federal agencies providing authoritative taxonomic information for plants, animals, fungi, and microbes.

- **Scope**: primarily North American species, but includes global taxa.
- **Content**: accepted names, synonyms, classifications, and authorities.
- **Identifiers**: TSN (Taxonomic Serial Number), a stable unique identifier.
- **Use**: authoritative taxonomy for US government agencies; widely used in North America.
- **Updates**: continuous; maintained by taxonomic experts.

## WoRMS (World Register of Marine Species)

WoRMS is the authoritative register of marine species names.

- **Scope**: marine and brackish-water species (animals, plants, fungi, protists).
- **Content**: accepted names, synonyms, classifications, and authorities.
- **Identifiers**: AphiaID, a stable unique identifier.
- **Use**: standard taxonomy for marine biology; widely used in marine research.
- **Updates**: continuous; maintained by taxonomic editors.

## NCBI Taxonomy

NCBI Taxonomy is the taxonomy database used by NCBI's genetic sequence databases (GenBank, SRA).

- **Scope**: all organisms with sequence data in GenBank.
- **Content**: taxonomic hierarchy, names, and identifiers.
- **Identifiers**: taxid (numeric identifier), linked to GenBank records.
- **Use**: linking genetic sequences to taxa; phylogenetic analysis.
- **Updates**: continuous; based on GenBank submissions and taxonomic curation.

## AnimalBase

AnimalBase is a database of animal names maintained by the Zoological Museum of Copenhagen.

- **Scope**: all animal taxa described since Linnaeus (1758).
- **Content**: original descriptions, type specimens, authors, and references.
- **Identifiers**: unique identifiers for each taxon and name.
- **Use**: nomenclatural research, historical taxonomy, type specimen tracking.
- **Updates**: ongoing project.

## ZooBank

ZooBank is the official registry of zoological nomenclature, established under the ICZN.

- **Scope**: all new animal names published since 2000.
- **Content**: names, authors, publications, and registration numbers.
- **Identifiers**: LSID (Life Science Identifier) for each name.
- **Use**: official registration of new names; nomenclatural validation.
- **Requirement**: new names must be registered in ZooBank to be validly published.

## How to use taxonomic databases

### Resolving names

- Use GBIF Backbone Taxonomy to resolve name variants to accepted names.
- Use CoL or ITIS to check authoritative classifications.
- Use WoRMS for marine species.
- Use NCBI Taxonomy for genetic sequence data.

### Citing taxonomy

- Cite the database and access date.
- Include the identifier (GBIF key, TSN, AphiaID, taxid) for traceability.
- Note the version or release date if relevant.

### Handling synonyms

- Preserve all synonyms; do not delete them.
- Link synonyms to accepted names.
- Note the authority and date of each name.

### Handling disputes

- Mark disputed classifications as disputed.
- Cite competing authorities.
- Note the evidence for each classification.

## References

- Catalogue of Life. <https://www.catalogueoflife.org>.
- GBIF Backbone Taxonomy. <https://www.gbif.org>.
- Integrated Taxonomic Information System (ITIS). <https://www.itis.gov>.
- World Register of Marine Species (WoRMS). <https://www.marinespecies.org>.
- NCBI Taxonomy. <https://www.ncbi.nlm.nih.gov/taxonomy>.
- ZooBank. <https://zoobank.org>.
- International Commission on Zoological Nomenclature. *International Code of Zoological Nomenclature* (4th ed., 1999).
