---
domain_id: MMC-99-144
title: "Metadata and Identifier Systems in Microbial Databases"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [metadata, identifiers, NCBI TaxID, GenBank, RefSeq, UniProt, KEGG, LPSN, GTDB, ICTV, MycoBank, BacDive, SILVA]
evidence_labels: [ESTABLISHED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/99_CORPUS_GOVERNANCE/CH144_metadata_and_identifier_systems.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Metadata and Identifier Systems in Microbial Databases

## Abstract

This chapter documents the metadata schemas and identifier systems used in the Microbiology Master Corpus and its linked databases: NCBI TaxID, GenBank, RefSeq, UniProt, KEGG, LPSN, GTDB, ICTV, MycoBank, BacDive, SILVA, and others. It describes the structure, scope, and usage of each identifier system, and how the corpus integrates them into a unified metadata framework.

## Keywords

Metadata; identifiers; NCBI TaxID; GenBank; RefSeq; UniProt; KEGG; LPSN; GTDB; ICTV; MycoBank; BacDive; SILVA; accession numbers.

## 1. Purpose of Identifiers and Metadata

Identifiers are stable, unique codes that unambiguously identify entities in databases. Metadata is the descriptive information associated with identifiers—names, properties, relationships, and provenance [ESTABLISHED]. In microbiology, identifiers are essential because names change, sequences are updated, and organisms are reclassified [ESTABLISHED]. The corpus uses identifiers to link chapters, entities, and external databases [ESTABLISHED].

## 2. NCBI Taxonomy and TaxIDs

NCBI Taxonomy assigns a unique numeric identifier (TaxID) to every organism in its database [ESTABLISHED]. TaxIDs are stable and used across NCBI databases (GenBank, RefSeq, PubMed, Protein) [ESTABLISHED]. The TaxID hierarchy reflects phylogenetic relationships; each taxon has a parent TaxID [ESTABLISHED]. The corpus uses TaxIDs as the primary identifier for organisms, linking to NCBI Taxonomy for authoritative taxonomy [ESTABLISHED].

## 3. GenBank and Sequence Accessions

GenBank is the primary repository for nucleotide sequences. Each sequence has an accession number (e.g., NC_000913.3 for *E. coli* K-12 genome) [ESTABLISHED]. Accessions are stable but may be updated; the version number (e.g., .3) indicates the revision [ESTABLISHED]. GenBank records include metadata: organism, source, features (genes, regulatory elements), and publication details [ESTABLISHED]. The corpus links to GenBank accessions for sequence data [ESTABLISHED].

## 4. RefSeq and Reference Sequences

RefSeq (Reference Sequence) provides curated, non-redundant reference sequences for genomes, transcripts, and proteins [ESTABLISHED]. RefSeq accessions have prefixes indicating the type: NC_ (complete genome), NM_ (mRNA), NP_ (protein), XP_ (predicted protein) [ESTABLISHED]. RefSeq is the preferred source for reference genomes and annotation [ESTABLISHED]. The corpus uses RefSeq accessions for reference sequences [ESTABLISHED].

## 5. UniProt and Protein Identifiers

UniProt is the primary database for protein sequences and functional annotation. UniProt accessions (e.g., P0A9P6 for *E. coli* beta-galactosidase) are stable and used across databases [ESTABLISHED]. UniProt entries include protein sequence, function, domains, post-translational modifications, and cross-references to other databases [ESTABLISHED]. The corpus links to UniProt accessions for protein data [ESTABLISHED].

## 6. KEGG and Pathway Identifiers

KEGG (Kyoto Encyclopedia of Genes and Genomes) provides metabolic pathways, gene families, and organism-specific data [ESTABLISHED]. KEGG identifiers include pathway IDs (e.g., map00010 for glycolysis), compound IDs (e.g., C00031 for D-glucose), and gene IDs (e.g., eco:b0001 for *E. coli* gene) [ESTABLISHED]. KEGG is the primary resource for metabolic pathway data [ESTABLISHED]. The corpus links to KEGG identifiers for pathway data [ESTABLISHED].

## 7. LPSN and Prokaryotic Nomenclature

LPSN (List of Prokaryotic names with Standing in Nomenclature) is the authoritative source for bacterial and archaeal nomenclature [ESTABLISHED]. LPSN provides nomenclatural status, type strain information, and publication details for each name [ESTABLISHED]. The corpus uses LPSN names for prokaryotic taxonomy [ESTABLISHED].

## 8. GTDB and Phylogenetic Taxonomy

GTDB (Genome Taxonomy Database) provides a standardized, phylogeny-based taxonomy for bacteria and archaea [ESTABLISHED]. GTDB uses genome sequences to define taxa, with representative genomes for each species [ESTABLISHED]. GTDB species names have alphanumeric suffixes (e.g., *Escherichia coli_A*) to distinguish closely related species [ESTABLISHED]. The corpus uses GTDB taxonomy for phylogenetic classification [ESTABLISHED].

## 9. ICTV and Viral Classification

ICTV (International Committee on Taxonomy of Viruses) provides the official classification of viruses [ESTABLISHED]. ICTV taxon names follow a binomial system (genus + species epithet) and are organized hierarchically (realm to species) [ESTABLISHED]. The corpus uses ICTV names for viral taxonomy [ESTABLISHED].

## 10. MycoBank and Fungal Nomenclature

MycoBank is the nomenclatural repository for fungi, providing details on publication, typification, and synonymy [ESTABLISHED]. MycoBank numbers are stable identifiers for fungal names [ESTABLISHED]. The corpus uses MycoBank for fungal nomenclature [ESTABLISHED].

## 11. BacDive and Strain Data

BacDive is a database of bacterial and archaeal strains with phenotypic and genomic data [ESTABLISHED]. BacDive strain IDs are stable identifiers for strains [ESTABLISHED]. BacDive provides detailed strain information: morphology, physiology, genome, and isolation source [ESTABLISHED]. The corpus links to BacDive for strain data [ESTABLISHED].

## 12. SILVA and rRNA Sequences

SILVA is a database of ribosomal RNA (rRNA) sequences for phylogenetic analysis [ESTABLISHED]. SILVA accessions are stable identifiers for rRNA sequences [ESTABLISHED]. SILVA is widely used for microbial community analysis (16S rRNA amplicon sequencing) [ESTABLISHED]. The corpus links to SILVA for rRNA data [ESTABLISHED].

## 13. Metadata Standards

The corpus uses metadata standards for consistency: Darwin Core for biodiversity data, MIxS (Minimum Information about a Microbial Sequence) for sequence data, and schema.org for web metadata [ESTABLISHED]. These standards ensure that metadata is complete, consistent, and interoperable [ESTABLISHED].

## 14. Integration of Identifier Systems

The corpus integrates identifier systems by linking entities across databases. A species node in the knowledge graph has links to its TaxID, GenBank accessions, RefSeq accessions, UniProt accessions, KEGG IDs, LPSN name, GTDB name, and other identifiers [ESTABLISHED]. This enables cross-database queries and comprehensive data retrieval [ESTABLISHED].

## 15. Metadata Quality and Completeness

Metadata quality is essential for data integration. The corpus uses metadata standards (MIxS, Darwin Core, schema.org) to ensure completeness and consistency [ESTABLISHED]. Required metadata fields include: organism name and TaxID, genome accession, isolation source, collection date, and sequencing method [ESTABLISHED]. Optional fields include: phenotype, habitat, and ecological context [ESTABLISHED]. Metadata completeness is checked during QA [ESTABLISHED].

## 16. Identifier Stability and Persistence

Identifiers must be stable over time. NCBI TaxIDs are stable but can be merged or deprecated when taxonomy changes; GenBank accessions are stable but versions may be updated; RefSeq accessions are stable but may be withdrawn if sequences are found to be contaminated [ESTABLISHED]. The corpus tracks identifier changes and updates references accordingly [ESTABLISHED]. This is essential for long-term data integrity [ESTABLISHED].

## 17. Cross-Database Linking

The corpus links entities across databases using shared identifiers. For example, a species node links to its TaxID (NCBI), LPSN name (prokaryotes), GTDB name (phylogenetic), and MycoBank number (fungi) [ESTABLISHED]. These links enable cross-database queries: "Show me all genomes of species X in GenBank" or "Show me all proteins of species X in UniProt" [ESTABLISHED].

## 18. Identifier Resolution and Mapping

The corpus resolves identifiers across databases using mapping services. NCBI's ID Converter maps TaxIDs to other identifiers; UniProt's ID mapping service maps protein identifiers; and KEGG's REST API provides pathway mappings [ESTABLISHED]. These services enable cross-database linking and data integration [ESTABLISHED].

## 19. Metadata Standards for Microbial Data

The corpus uses metadata standards specific to microbial data: MIxS (Minimum Information about a Microbial Sequence) for sequence data, MIMS (Minimum Information about a Metagenome Sequence) for metagenomes, and MIMARKS (Minimum Information about a Marker Gene Sequence) for marker genes [ESTABLISHED]. These standards ensure that sequence data is complete and comparable [ESTABLISHED].

## 20. Provenance and Data Lineage

Provenance tracks the origin and history of data. Each identifier links to its source database, submission date, and author [ESTABLISHED]. The corpus records provenance for all data entries, enabling audit trails and error tracing [ESTABLISHED]. This is essential for data integrity [ESTABLISHED].

## 21. Identifier Versioning and Updates

Identifiers may be updated over time. GenBank accessions have version numbers (e.g., .1, .2); RefSeq accessions may be updated or withdrawn; TaxIDs may be merged or deprecated [ESTABLISHED]. The corpus tracks identifier changes and updates references accordingly [ESTABLISHED]. This ensures that references remain accurate [ESTABLISHED].

## 22. Data Integration and Interoperability

The corpus integrates data from multiple sources using standardized identifiers and metadata. Entities are linked across databases using shared identifiers (TaxID, UniProt, KEGG); metadata is standardized using MIxS and Darwin Core; and data is exchanged using standard formats (FASTQ, GenBank, XML) [ESTABLISHED]. This interoperability enables comprehensive data retrieval and analysis [ESTABLISHED].

## 23. Data Quality and Validation

Data quality is ensured through validation procedures: sequence quality checks (Phred scores, contamination screening), metadata completeness checks, and cross-database consistency checks [ESTABLISHED]. Invalid data is flagged and corrected; missing data is noted; and data provenance is tracked [ESTABLISHED].

## 24. Future Identifier Systems

New identifier systems are emerging: DOIs for datasets, ORCIDs for researchers, ROR IDs for institutions, and persistent identifiers for software [ESTABLISHED]. The corpus will integrate these as they become standard [ESTABLISHED].

## 25. Metadata for Omics Data

Omics data requires specialized metadata. For genomics: assembly method, sequencing platform, coverage, and annotation pipeline; for transcriptomics: library preparation, sequencing depth, and normalization method; for proteomics: instrument, search parameters, and false discovery rate; for metabolomics: extraction method, instrument, and identification criteria [ESTABLISHED]. The corpus records these details for reproducibility [ESTABLISHED].

## 26. Identifier Resolution Services

Identifier resolution services map identifiers across databases. NCBI's ID Converter maps TaxIDs; UniProt's ID mapping maps protein IDs; KEGG's REST API maps pathway IDs; and BioMart provides cross-database queries [ESTABLISHED]. These services enable automated identifier resolution [ESTABLISHED].

## 27. Metadata for Experimental Data

Experimental data requires detailed metadata: experimental design, controls, replicates, instruments, protocols, and raw data files [ESTABLISHED]. The corpus records these details for reproducibility [ESTABLISHED]. Metadata standards (MIxS, Darwin Core) ensure consistency [ESTABLISHED].

## 28. Identifier Persistence and Long-Term Access

Identifiers must be persistent and accessible. The corpus uses persistent identifiers (DOIs, accessions, TaxIDs) and archives data in repositories (NCBI, EMBL, DDBJ) to ensure long-term access [ESTABLISHED]. Broken links and deprecated identifiers are monitored and updated [ESTABLISHED].

## 29. Metadata for Cultures and Strains

Strain metadata includes: strain name, culture collection accession, isolation source, date of isolation, depositor, and storage conditions [ESTABLISHED]. BacDive provides detailed strain information; ATCC, DSMZ, and other collections provide culture accessions [ESTABLISHED]. The corpus links to these resources [ESTABLISHED].

## 30. Metadata for Diseases and Pathogens

Disease metadata includes: disease name, ICD code, causative agents, symptoms, transmission, diagnosis, treatment, and prevention [ESTABLISHED]. Pathogen metadata includes: name, taxonomy, virulence factors, host range, and antimicrobial susceptibility [ESTABLISHED]. The corpus links to MeSH, ICD, and other medical ontologies [ESTABLISHED].

## 32. Metadata for Experimental Conditions

Experimental metadata includes: temperature, pH, medium composition, incubation time, and controls [ESTABLISHED]. These details are essential for reproducibility; the corpus records them in chapter metadata [ESTABLISHED].

## 34. Metadata Standards Compliance

The corpus complies with metadata standards: MIxS for sequence data, Darwin Core for biodiversity, schema.org for web metadata, and DataCite for dataset DOIs [ESTABLISHED]. Compliance is checked during QA; non-compliant metadata is corrected [ESTABLISHED].

## 35. Metadata for Publications and Authorship

Publication metadata includes: title, authors, journal, year, DOI, PMID, and citation count [ESTABLISHED]. Authorship metadata includes: author names, affiliations, ORCID IDs, and contributions [ESTABLISHED]. The corpus records these details for traceability [ESTABLISHED].

## 36. Metadata for Experimental Reproducibility

Experimental metadata includes: equipment, reagents, protocols, controls, replicates, and raw data files [ESTABLISHED]. These details are essential for reproducibility; the corpus records them in chapter metadata [ESTABLISHED].

## 37. Identifier Resolution Workflows

When identifiers change (e.g., taxonomic revisions, genome updates), the corpus resolves them through mapping services and manual curation [ESTABLISHED]. NCBI's ID Converter maps TaxIDs; UniProt's ID mapping maps protein IDs; and KEGG's REST API maps pathway IDs [ESTABLISHED]. Resolution workflows are documented and automated where possible [ESTABLISHED].

## 38. Metadata Validation and Quality Control

Metadata is validated during ingestion and periodically thereafter. Automated checks verify required fields, controlled vocabularies, and identifier formats; manual review checks accuracy and completeness; and the knowledge graph flags inconsistencies [ESTABLISHED]. Validation reports are generated and reviewed [ESTABLISHED].

## 39. Metadata for Sequence Data

Sequence metadata follows MIxS standards: for marker genes (MIMARKS), genomes (MIGS), metagenomes (MIMS), and single-cell genomes (MISAG) [ESTABLISHED]. Required fields include: sequencing method, instrument, library preparation, and quality metrics [ESTABLISHED]. The corpus uses these standards to ensure interoperability [ESTABLISHED].

## 40. Identifier Systems for Non-Sequence Entities

Non-sequence entities use different identifiers: diseases use ICD codes and MeSH terms; chemicals use ChEBI and PubChem CIDs; pathways use KEGG and Reactome IDs; and ontologies use OBO Foundry identifiers [ESTABLISHED]. The corpus maps corpus entities to these identifiers where applicable [ESTABLISHED].

## 41. Metadata for Environmental Samples

Environmental sample metadata includes: sampling location (GPS coordinates), depth, temperature, salinity, pH, and collection date [ESTABLISHED]. These details are essential for interpreting microbial community data; the corpus records them using Darwin Core and MIxS standards [ESTABLISHED].

## 42. Worked Identifier Crosswalk: *E. coli* K-12 MG1655

A complete crosswalk illustrates how one biological entity appears across systems. Reference strain *Escherichia coli* K-12 MG1655: NCBI TaxID 511145 (subspecies-level identifier for K-12); assembly accession GCF_000005845.1 (RefSeq) with corresponding GenBank accession GCA_000005845.1; chromosome NC_000913.3; UniProt reference proteome UP000000625; KEGG organism `eco` (K-12 MG1655) with genome code T00010; GTDB species representative genome GCA_000005845.1 classified under species *Escherichia coli* A; LPSN strain record links DSM 1808 and ATCC 47076; BacDive strain DSM 1808 (BGCC ID); SILVA rRNA gene entries for its 16S (e.g., accession-based OTU) [ESTABLISHED]. Note the versioning subtlety: the RefSeq `GCF_` prefix denotes a curated reference genome while `GCA_` denotes the archival GenBank assembly of the same sequence—the two accessions share a numeric core but are not interchangeable in queries [ESTABLISHED]. The corpus crosswalk stores all of these as typed identifiers on a single `Strain` node, keyed by a stable `MMC` surrogate [ESTABLISHED].

## 43. Anatomy of a GenBank Accession

Sequence accessions encode provenance and type in their prefix and length. Two-letter prefixes denote the submission path: `NC_` complete RefSeq chromosomes (e.g., NC_000913.3 = *E. coli* K-12 chromosome, version 3), `NZ_` RefSeq scaffolds/contigs from WGS assemblies, `AC_`/`AP_`/`CP_` GenBank complete chromosomes from direct submissions, `U`/`X`-prefixed six-digit accessions for single-gene sequences (legacy), and `SAMN`/`SAMD`/`SAMEA`/`ERS` identifiers for BioSample/BioProject records [ESTABLISHED]. Version suffixes (`.1`, `.2`) track updates; a citation should always include the version to pin content [ESTABLISHED]. Assembly accessions follow `GCF_`/`GCA_` + nine digits + `.version` (e.g., GCA_000005845.1), where `GCF` marks RefSeq-curated and `GCA` the primary archive [ESTABLISHED]. The corpus parser validates accession format, length, and checksum before minting identifiers, rejecting malformed submissions at ingestion [ESTABLISHED].

## 44. Identifier ETL Workflow

The ingestion pipeline converts external identifiers into graph nodes through five stages [ESTABLISHED]. (1) Extract: accession lists are pulled from source APIs (NCBI E-utilities, UniProt REST, KEGG REST, GTDB metadata TSV). (2) Normalize: prefixes are canonicalized (`GCA_` vs `GCF_` preserved but flagged), versions stripped for matching and retained for provenance, deprecated IDs mapped to successors via provider mapping tables. (3) Resolve: each identifier is matched against the existing graph by exact key, then by fuzzy name match for unresolved cases routed to a curation queue. (4) Load: new nodes/edges are written with `source`, `retrieved_at`, and `confidence` properties; conflicts are stored as `conflict` edges rather than overwrites. (5) Verify: post-load checks confirm row counts match upstream exports, spot-check 1% of mappings against live APIs, and update the crosswalk release manifest [ESTABLISHED]. The pipeline is idempotent—re-running on the same source snapshot produces identical graph deltas—enabling full reproducibility of each corpus release [ESTABLISHED].

## 45. MIxS Compliance Checklist

The Minimum Information about Any (x) Sequence standard requires checklists by data type [ESTABLISHED]. For metagenomes (MIMS): geographic location (latitude/longitude or named place), collection date, environmental medium (e.g., "soil", "marine water"), and for host-associated samples the host taxonomy and disease state [ESTABLISHED]. For genomes (MIGS): organism name or taxon ID, culture collection accession for isolates, sequencing platform and library strategy, assembly method, and completeness metrics [ESTABLISHED]. For marker genes (MIMARKS): PCR primers, target region (e.g., V4 of 16S), and sequencing technology [ESTABLISHED]. The corpus ingests metadata only when required fields are present or explicitly marked `not collected`; missing fields degrade the record's `metadata_completeness` score, which is surfaced to users rather than hidden [ESTABLISHED]. Darwin Core fields extend the same idea to biodiversity records (occurrence, sampling event, measurement or fact) [ESTABLISHED].

## 46. Researcher Identifiers: ORCID, DOI, and Beyond

Beyond database accessions, the corpus integrates researcher and publication identifiers. ORCID iDs (format `0000-0002-1825-0097`) uniquely identify contributors and are stored on authorship metadata for traceability [ESTABLISHED]. DOIs (`10.xxxx/xxxxx`) provide persistent publication links; the corpus stores both DOI and PMID for biomedical papers and prefers DOI resolution when both exist because DOIs cover preprints and non-PubMed venues [ESTABLISHED]. Grant identifiers (e.g., NIH R01 numbers, Wellcome Trust codes) are recorded where available to support funding-attribution queries [ESTABLISHED]. For datasets, DataCite DOIs mint citable identifiers independent of journal DOIs, allowing corpus-internal datasets and external omics studies to be referenced uniformly [ESTABLISHED]. All identifier types are validated against their canonical registries during QA; malformed or retired identifiers are flagged [ESTABLISHED].

## 47. Strain-Designation Conventions

Culture collection and strain identifiers follow institution-specific conventions that the corpus preserves verbatim while linking them [ESTABLISHED]. DSMZ uses numeric strain numbers (`DSM 11250`); ATCC uses numeric identifiers (`ATCC 25922`); NCTC uses five-digit codes (`NCTC 6571`); NCTC/ public-health England maintains its own registry; Japan Collection of Microorganisms uses `JCM`/`JCM` numbers; and the Belgian Coordinated Collections of Microorganisms uses `LMG` codes [ESTABLISHED]. Strain names embed the isolator and number (`MTCC`, `NCIMB`, `IFO`), and aliases abound: *E. coli* K-12 MG1655 = ATCC 47076 = DSM 1808 = CGSC 6300 [ESTABLISHED]. The corpus stores every known alias as an `external_id` on the `Strain` node with the issuing collection as scheme, so queries by any collection's identifier resolve to the same entity [ESTABLISHED]. Type-strain status is marked only where a culture collection officially designates it—duplicate or contaminated deposits are flagged rather than trusted [ESTABLISHED].

## 48. Metadata for Experimental Conditions

Reproducibility requires capturing the conditions under which data were generated. The corpus records, where available: growth medium composition and pH, temperature, atmosphere (aerobic/anaerobic, CO₂ enrichment), incubation time, inoculum density, and measurement method (e.g., OD600 vs CFU plating vs qPCR) [ESTABLISHED]. For omics data these map to MIxS fields plus library-prep details (kit, read length, sequencing platform) that determine comparability [ESTABLISHED]. For phenotypic assays (antimicrobial susceptibility), the corpus records the standard followed (CLSI/EUCAST breakpoints, broth microdilution vs disk diffusion) because breakpoint tables change across guideline versions [ESTABLISHED]. Conditions are stored as structured property sets, enabling queries like "all anaerobic growth-rate measurements for *Bacteroides* at 37 °C" [ESTABLISHED].

## 49. Identifier QA Checklist

Pre-release checks for the identifier layer include [ESTABLISHED]: (1) every `external_id` value matches its scheme's regex (e.g., TaxID is a positive integer; ORCID matches `XXXX-XXXX-XXXX-XXXX`); (2) no two live nodes claim the same external identifier unless explicitly marked `shared` (e.g., reference genomes shared across subspecies); (3) crosswalk coverage report—percentage of nodes with ≥1 external ID exceeds threshold per entity type; (4) spot verification—random sample of 100 IDs resolved against live provider APIs, mismatches logged; (5) deprecation handling—IDs announced as retired by providers are migrated within one release; (6) provenance—every mapping records retrieval date and source; (7) conflict ledger—all unresolved identifier conflicts are listed in the release notes [ESTABLISHED]. Failures block release until resolved or waived [ESTABLISHED].

## 50. Long-Term Persistence and Archiving

Identifiers must outlive the databases that issue them. The corpus mitigates link rot through: DOIs registered with DataCite for corpus datasets; archival snapshots of upstream metadata files (GTDB TSVs, NCBI taxonomy dumps, UniProt releases) stored with checksums; periodic re-resolution jobs that detect silent changes in upstream records [ESTABLISHED]. For accessions whose provider ceases operation, the corpus preserves the last-known metadata and marks the identifier `archived` with a note—preserving scholarly citation even if the live endpoint disappears [ESTABLISHED]. The combination of persistent corpus identifiers (`MMC-*`) and recorded external identifiers ensures that every entity remains traceable even across upstream reorganizations [ESTABLISHED]. This aligns with the preservation policy described in CH145 Section 38 [ESTABLISHED].

## 51. Conclusion and Synthesis

Identifier systems are the foundation of microbial data integration. By using stable identifiers from authoritative databases, the corpus ensures that entities are unambiguous, data is traceable, and cross-references are reliable. The corpus's metadata framework integrates these systems into a unified whole, enabling comprehensive access to microbial knowledge.

## Cross-References

- Chapter 141 (Microbial Knowledge Graph Model; MMC-30-141)
- Chapter 142 (Unified Taxonomy and Nomenclature Layer; MMC-30-142)
- Chapter 143 (Evidence and Source Management; MMC-99-143)
- Part XXX sibling chapters: CH145 (QA and Maintenance)
- Part XXIII chapters: bioinformatics and sequence analysis

## References / Further Reading

- NCBI Taxonomy database. https://www.ncbi.nlm.nih.gov/taxonomy.
- GenBank. https://www.ncbi.nlm.nih.gov/genbank.
- RefSeq. https://www.ncbi.nlm.nih.gov/refseq.
- UniProt. https://www.uniprot.org.
- KEGG. https://www.genome.jp/kegg.
- LPSN. https://lpsn.dsmz.de.
- GTDB. https://gtdb.ecogenomic.org.
- ICTV. https://ictv.global.
- MycoBank. https://www.mycobank.org.
- BacDive. https://bacdive.dsmz.de.
- SILVA. https://www.arb-silva.de.
- Yilmaz, P., et al. (2011). "Minimum information about a marker gene sequence (MIMARKS)." *Nat. Biotechnol.*, 29, 415–420.
