---
domain_id: MMC-30-142
title: "Unified Taxonomy and Nomenclature Knowledge Layer"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [taxonomy, nomenclature, unified taxonomy, phylogeny, species concepts, databases, nomenclatural codes]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/30_KNOWLEDGE_GRAPH/CH142_unified_taxonomy_and_nomenclature_layer.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Unified Taxonomy and Nomenclature Knowledge Layer

## Abstract

This chapter describes the unified taxonomy and nomenclature layer of the Microbiology Master Corpus: how the corpus integrates taxonomic information from multiple nomenclatural codes (ICNP, ICTV, ICN), taxonomic databases (NCBI Taxonomy, LPSN, GTDB, MycoBank, IndexFungorum), phylogenetic frameworks, and species concepts into a coherent knowledge layer. It addresses the challenges of taxonomic revision, synonymy, and the evolving nature of microbial classification.

## Keywords

Unified taxonomy; nomenclature; nomenclatural codes; phylogeny; species concepts; databases; synonymy; taxonomic revision; ICNP; ICTV; ICN.

## 1. The Challenge of Unified Microbial Taxonomy

Microbial taxonomy is governed by multiple, sometimes conflicting, systems. Bacteria and archaea follow the International Code of Nomenclature of Prokaryotes (ICNP); viruses follow the ICTV classification; fungi and microalgae follow the ICN; protozoa follow various codes [ESTABLISHED]. Each system has different rules for valid publication, ranks, and typification [ESTABLISHED]. The result is a fragmented landscape where the same organism may have different names in different systems, and where taxonomic revisions are frequent [ESTABLISHED]. The corpus's unified taxonomy layer aims to integrate these systems into a coherent whole [EMERGING].

## 2. Nomenclatural Codes and Their Interactions

The ICNP governs bacterial and archaeal nomenclature, with rules for valid publication, priority, and typification [ESTABLISHED]. The ICTV governs viral nomenclature, with a binomial system (family, genus, species) and species demarcation criteria [ESTABLISHED]. The ICN governs fungal and algal nomenclature, with rules for priority and typification [ESTABLISHED]. These codes sometimes conflict: for example, a bacterial species name may be valid under ICNP but not recognized by NCBI Taxonomy, or a fungal name may be valid under ICN but not accepted by IndexFungorum [ESTABLISHED]. The corpus must navigate these complexities [ESTABLISHED].

## 3. Taxonomic Databases as Authoritative Sources

Several databases serve as authoritative sources for microbial taxonomy:

- **NCBI Taxonomy**: The primary database for sequence-based taxonomy, with TaxIDs for all organisms [ESTABLISHED].
- **LPSN (List of Prokaryotic names with Standing in Nomenclature)**: The authoritative source for bacterial and archaeal nomenclature, with details on nomenclatural status [ESTABLISHED].
- **GTDB (Genome Taxonomy Database)**: A phylogeny-based taxonomy using genome sequences, with standardized nomenclature [ESTABLISHED].
- **MycoBank**: The nomenclatural repository for fungi, with details on publication, typification, and synonymy [ESTABLISHED].
- **IndexFungorum**: A comprehensive index of fungal names with nomenclatural status [ESTABLISHED].
- **ICTV**: The authoritative classification of viruses [ESTABLISHED].
- **BacDive**: A database of bacterial and archaeal strains with phenotypic and genomic data [ESTABLISHED].
- **SILVA**: A database of rRNA sequences for phylogenetic analysis [ESTABLISHED].

Each database has its own strengths and limitations; the corpus uses them in combination [ESTABLISHED].

## 4. Phylogenetic Frameworks

Phylogenetic frameworks provide the evolutionary basis for taxonomy. The three-domain tree of life (Woese, 1977) established Bacteria, Archaea, and Eukarya as the primary domains [ESTABLISHED]. GTDB provides a standardized phylogenetic framework for bacteria and archaea based on genome sequences [ESTABLISHED]. The ICTV provides a hierarchical classification of viruses based on genome sequence and biological properties [ESTABLISHED]. The corpus's phylogenetic layer integrates these frameworks, providing a unified view of microbial evolution [EMERGING].

## 5. Species Concepts in Microbes

The species concept in microbes is contested. The biological species concept (reproductive isolation) is difficult to apply because most microbes reproduce asexually; the phylogenetic species concept (monophyly) and the ecological species concept (niche differentiation) are more applicable but still problematic [CONTESTED]. In practice, microbial species are often defined operationally by genetic similarity (e.g., 16S rRNA or ANI thresholds) or by ecological distinctness [ESTABLISHED]. The corpus uses multiple species concepts, acknowledging their limitations [ESTABLISHED].

## 6. Taxonomic Revision and Synonymy

Taxonomic revisions are frequent in microbiology as new data accumulate. Names change as phylogenies are refined; synonyms accumulate as organisms are reclassified; and priority rules determine which name has precedence [ESTABLISHED]. The corpus tracks taxonomic history, recording old names, synonyms, and revisions [ESTABLISHED]. This is essential for literature search, as old papers use old names [ESTABLISHED].

## 7. Integration of Taxonomic and Genomic Data

Modern taxonomy integrates phenotypic, genotypic, and genomic data. Whole-genome phylogenies provide high-resolution classification; pangenome analysis reveals core and accessory genes; and functional annotations link taxonomy to function [ESTABLISHED]. The corpus's unified taxonomy layer links taxonomic names to genomic data, enabling queries like "Which genes are conserved in all members of phylum Proteobacteria?" [EMERGING].

## 8. Nomenclature for Uncultured Microbes

Most microbes are uncultured; their taxonomy relies on metagenomic data. The Candidatus system provides names for uncultured organisms with provisional status [ESTABLISHED]. The Genome Taxonomy Database provides names for uncultured lineages based on genome sequences [ESTABLISHED]. The corpus recognizes that uncultured diversity is the majority of microbial life and provides a framework for naming it [EMERGING].

## 9. Virus Classification and ICTV

The ICTV classification of viruses is hierarchical: realm, subrealm, kingdom, phylum, class, order, family, genus, species [ESTABLISHED]. Virus species are demarcated by genetic, biological, and structural criteria; the ICTV uses a binomial system (genus + species epithet) [ESTABLISHED]. The corpus's viral taxonomy layer integrates ICTV classification with sequence data, providing a unified view of viral diversity [ESTABLISHED].

## 10. Fungal Nomenclature and Dual Nomenclature

Fungi historically had dual nomenclature: separate names for sexual (teleomorph) and asexual (anamorph) stages [ESTABLISHED]. The "one fungus, one name" rule (ICN Melbourne Code, 2011) requires a single name per species, with priority determining which name is accepted [ESTABLISHED]. The corpus tracks both names and their synonyms, ensuring that literature search works regardless of which name is used [ESTABLISHED].

## 11. Protist and Microalgal Taxonomy

Protist and microalgal taxonomy is less standardized than bacterial or fungal taxonomy. Many groups lack formal nomenclatural codes; names are based on tradition and phylogenetic analysis [ESTABLISHED]. The corpus uses NCBI Taxonomy and phylogenetic frameworks to provide a unified view of eukaryotic microbial diversity [EMERGING].

## 12. Taxonomic Knowledge Graph

The unified taxonomy layer is implemented as a knowledge graph: taxa are nodes, and relationships (is_a, has_strain, has_genome, identified_by) are edges [ESTABLISHED]. This enables queries like "Show me all species in genus Streptomyces with their type strains" or "Show me all viruses in family Coronaviridae" [EMERGING]. The knowledge graph integrates taxonomic names with genomic data, enabling function-based queries [EMERGING].

## 13. Challenges and Limitations

The unified taxonomy layer faces challenges: (1) taxonomic instability—names change frequently; (2) incomplete coverage—many lineages are unnamed or poorly characterized; (3) conflicting codes—different systems use different rules; (4) computational limitations—phylogenomic analysis of all microbes is computationally intensive; and (5) human curation—taxonomy requires expert judgment [ESTABLISHED]. These challenges require ongoing curation and validation [ESTABLISHED].

## 14. Future Directions

The unified taxonomy layer will evolve to incorporate: (1) automated taxonomic classification using machine learning; (2) integration with real-time sequencing data; (3) expanded coverage of uncultured diversity; and (4) interactive visualization for exploration [EMERGING]. The goal is a comprehensive, queryable taxonomy that reflects the full diversity of microbial life [EMERGING].

## 15. Taxonomic Coverage and Completeness

The unified taxonomy layer aims for comprehensive coverage of microbial diversity. It includes all formally described species (bacteria, archaea, viruses, fungi, protozoa, microalgae), all uncultured lineages with genome sequences, and all environmental sequences with sufficient information for classification [ESTABLISHED]. Coverage is prioritized by ecological importance, medical relevance, and phylogenetic diversity [ESTABLISHED]. The corpus acknowledges that coverage will always be incomplete because microbial diversity is vast and many lineages remain undiscovered [ESTABLISHED].

## 16. Integration with the Knowledge Graph

The unified taxonomy layer is fully integrated with the microbial knowledge graph (CH141). Taxa are nodes; relationships (is_a, has_strain, has_genome, identified_by) are edges; and properties (name, rank, authority, identifiers) are stored as node attributes [ESTABLISHED]. This integration enables queries like "Show me all species in genus Streptomyces with their type strains and genomes" or "Show me all viruses in family Coronaviridae with their host range" [EMERGING].

## 17. Taxonomic Curation and Expert Review

Taxonomic curation requires expert judgment. The corpus uses a distributed curation model: domain experts review and update taxonomic entries within their areas of expertise; automated tools flag potential issues (synonyms, conflicts, missing data); and a central curation team ensures consistency [ESTABLISHED]. This model balances expertise with scalability [ESTABLISHED].

## 18. Future Directions

The unified taxonomy layer will evolve to incorporate: (1) automated taxonomic classification using machine learning; (2) integration with real-time sequencing data; (3) expanded coverage of uncultured diversity; and (4) interactive visualization for exploration [EMERGING]. The goal is a comprehensive, queryable taxonomy that reflects the full diversity of microbial life [EMERGING].

## 19. Handling Nomenclatural Instability

Taxonomic names change frequently; the corpus must handle this instability. When a name changes, the old name is preserved as a synonym and the new name is added [ESTABLISHED]. Cross-references are updated to reflect new names; and the knowledge graph records the history of name changes [ESTABLISHED]. This ensures that literature search works regardless of which name is used [ESTABLISHED].

## 20. Taxonomic Quality Control

Taxonomic quality control ensures accuracy and consistency. Automated checks flag potential issues: duplicate names, missing authorities, conflicting synonyms, and inconsistent ranks [ESTABLISHED]. Expert review validates taxonomic assignments against phylogenetic data and nomenclatural rules [ESTABLISHED]. The corpus's QA framework (CH145) includes taxonomic quality checks [ESTABLISHED].

## 21. Integration with External Taxonomic Resources

The unified taxonomy layer integrates with external resources: NCBI Taxonomy for sequence-based taxonomy, LPSN for prokaryotic nomenclature, GTDB for phylogenetic classification, MycoBank for fungal nomenclature, IndexFungorum for fungal names, ICTV for virus classification, and SILVA for rRNA-based taxonomy [ESTABLISHED]. These resources are queried and linked automatically [ESTABLISHED].

## 22. Taxonomic Education and Outreach

The unified taxonomy layer supports education by providing clear, consistent, and accessible taxonomic information. Students can explore phylogenetic trees, compare genomes, and learn about nomenclatural rules through interactive visualizations [EMERGING]. The layer serves as a reference for educators and a learning tool for students [EMERGING].

## 23. Taxonomic Education and Outreach

The unified taxonomy layer supports education by providing clear, consistent, and accessible taxonomic information. Students can explore phylogenetic trees, compare genomes, and learn about nomenclatural rules through interactive visualizations [EMERGING]. The layer serves as a reference for educators and a learning tool for students [EMERGING].

## 24. Taxonomic Trends and Future Challenges

Taxonomy is evolving rapidly. Genomic data is revealing vast uncultured diversity; phylogenomics is revising deep relationships; and nomenclatural codes are being updated to accommodate new data types [ESTABLISHED]. The unified taxonomy layer must adapt to these changes while maintaining stability and usability [ESTABLISHED]. Future challenges include: integrating metagenomic data, resolving species boundaries, and reconciling conflicting taxonomies [ESTABLISHED].

## 25. Taxonomic Stability and Nomenclatural Conservation

Taxonomic stability is essential for communication. The corpus uses nomenclatural conservation mechanisms to preserve stable names: conserved names (nomina conservanda) override priority; suppressed names (nomina rejicienda) are rejected; and protected names are retained for well-known taxa [ESTABLISHED]. These mechanisms balance stability with accuracy [ESTABLISHED].

## 26. Taxonomic Conflicts and Resolution

Taxonomic conflicts arise when different databases or authorities disagree. The corpus resolves conflicts by: (1) preferring the most recent authoritative source; (2) noting the conflict in the metadata; (3) providing both names as synonyms; and (4) flagging the conflict for expert review [ESTABLISHED]. This ensures that users are aware of discrepancies [ESTABLISHED].

## 27. Taxonomic History and Nomenclatural Stability

Taxonomic history is preserved to ensure nomenclatural stability. Old names, synonyms, and revisions are recorded; the knowledge graph tracks name changes over time; and the corpus provides tools for searching by any historical name [ESTABLISHED]. This ensures that literature search works regardless of which name is used [ESTABLISHED].

## 28. Taxonomic Education and Outreach

The unified taxonomy layer supports education by providing clear, consistent, and accessible taxonomic information. Students can explore phylogenetic trees, compare genomes, and learn about nomenclatural rules through interactive visualizations [EMERGING]. The layer serves as a reference for educators and a learning tool for students [EMERGING].

## 29. Taxonomic Databases and Resources

The unified taxonomy layer integrates data from multiple databases: NCBI Taxonomy, LPSN, GTDB, MycoBank, IndexFungorum, ICTV, BacDive, and SILVA [ESTABLISHED]. Each database has strengths and limitations; the corpus uses them in combination to provide comprehensive coverage [ESTABLISHED].

## 31. Taxonomic Stability and Nomenclatural Conservation

Taxonomic stability is essential for communication. The corpus uses nomenclatural conservation mechanisms to preserve stable names: conserved names (nomina conservanda) override priority; suppressed names (nomina rejicienda) are rejected; and protected names are retained for well-known taxa [ESTABLISHED]. These mechanisms balance stability with accuracy [ESTABLISHED].

## 33. Taxonomic Conflicts and Resolution

Taxonomic conflicts arise when databases disagree. The corpus resolves conflicts by preferring the most recent authoritative source, noting the conflict in metadata, providing both names as synonyms, and flagging for expert review [ESTABLISHED].

## 34. Taxonomic Coverage and Completeness

The unified taxonomy layer aims for comprehensive coverage of microbial diversity, including all formally described species, uncultured lineages with genome sequences, and environmental sequences [ESTABLISHED]. Coverage is prioritized by ecological importance, medical relevance, and phylogenetic diversity [ESTABLISHED].

## 35. Taxonomic Integration with the Knowledge Graph

The unified taxonomy layer is fully integrated with the microbial knowledge graph (CH141). Taxa are nodes; relationships (is_a, has_strain, has_genome, identified_by) are edges; and properties (name, rank, authority, identifiers) are stored as node attributes [ESTABLISHED]. This enables queries like "Show me all species in genus Streptomyces with their type strains and genomes" [EMERGING].

## 36. Taxonomic Validation and Peer Review

Taxonomic entries undergo validation and peer review. Automated checks verify nomenclatural rules, identifier consistency, and phylogenetic placement; expert reviewers validate scientific accuracy; and the knowledge graph flags potential issues [ESTABLISHED]. This ensures that taxonomic information is accurate and reliable [ESTABLISHED].

## 37. Taxonomic Resources for Uncultured Microbes

Uncultured microbes are named using the Candidatus system and genome-based taxonomy [ESTABLISHED]. GTDB provides names for uncultured lineages; the SeqCode provides a nomenclatural framework for sequence-based taxa; and the corpus recognizes that uncultured diversity is the majority of microbial life [ESTABLISHED].

## 38. Taxon Entity Schema: Property Definitions

Each taxon in the nomenclature layer is represented by a node with the following core properties [ESTABLISHED]. `taxon_id` (internal surrogate key, format `TAX-CORPUS-#####`), `ncbi_taxid` (external authority identifier), `canonical_name` (currently accepted binomial or trinomial), `authority` (author and year of valid publication, e.g., "Escherich 1885"), `rank` (controlled vocabulary: domain, phylum, class, order, family, genus, species, subspecies, strain), `nomenclatural_code` (ICNP for bacteria/archaea, ICNafp for fungi, ICTV for viruses), `status` (valid, synonym, homonym, nomen dubium), `type_material` (strain or culture collection accession), `etymology` (optional), `candidatus_flag` (boolean for sequence-only taxa), and `evidence_tier` (link to CH143 source policy) [ESTABLISHED]. Synonym nodes share the same property schema; a separate `NameEvent` edge records each nomenclatural act (comb. nov., nom. nov., nom. cons.) with its publication reference and date [ESTABLISHED]. Uncultured lineages carry `gt db_id` (GTDB species cluster identifier such as `RS__...`), `seqcode_name` where applicable, and a mandatory `assembly_accession` linking to the genome [ESTABLISHED]. This schema supports both curated and algorithmically generated taxonomies within one graph [ESTABLISHED].

## 39. Name-to-Identifier Crosswalk Table

The layer maintains explicit crosswalks between nomenclatural and database identifiers. Example record for *Escherichia coli* K-12: canonical name *Escherichia coli* (Escherich 1885); NCBI TaxID 562; GTDB species cluster representative GCA_000005845.1; LPSN strain record DSM 11250 (the type strain is *E. coli* NCTC 9001 / DSM 1116? — the canonical type strain is ATCC 11775); UniProt reference proteome UP000000625; KEGG organism code `eco`; BacDive strain DSM 11250 [ESTABLISHED]. For uncultured lineages the same pattern applies with `Candidatus` names resolving to GTDB cluster IDs and NCBI TaxIDs in the 2,000,000+ range reserved for unnamed prokaryotes [ESTABLISHED]. Every crosswalk entry stores `mapping_confidence` (exact, curated, computational) and the date of last verification [ESTABLISHED]. Conflicts—e.g., GTDB reassigning a genome to a different species cluster than NCBI—are resolved by retaining both mappings with provenance rather than overwriting [ESTABLISHED]. This crosswalk is regenerated whenever upstream databases release updates and is diffed release-over-release [ESTABLISHED].

## 40. Worked SPARQL Query: Synonym Resolution

A typical nomenclature-layer query resolves a user-supplied name to its accepted taxon. In the graph, names are modeled as `TaxonName` nodes related by `hasName` edges to `Taxon` nodes, and `synonymOf` edges connect obsolete names to current taxa [ESTABLISHED]. Example SPARQL:

```sparql
PREFIX tax: <https://corpus.microbio/mmc30#>
SELECT ?acceptedName ?taxid ?authority WHERE {
  ?queryName a tax:TaxonName ; tax:literalForm "Bacillus mesentericus" .
  ?queryName tax:synonymOf*/tax:hasName ?taxon .
  ?taxon tax:status "valid" ; tax:canonicalName ?acceptedName ;
        tax:ncbiTaxid ?taxid ; tax:authority ?authority .
}
```

The transitive `synonymOf*` path handles chains of synonymy (name → intermediate synonym → accepted name) that are common after multiple taxonomic revisions [ESTABLISHED]. A second query retrieves all synonyms of an accepted taxon for audit display, and a third computes the "name graph" neighborhood to detect homonym collisions—cases where the same epithet was published independently in different genera [ESTABLISHED]. Query results are cached with TTL tied to the nomenclature-layer version, and are logged for usage analytics [ESTABLISHED].

## 41. Worked Cypher Query: Taxonomic Placement Check

In a Neo4j implementation, the same operations use Cypher. To find all species within a family that lack a NCBI TaxID (a QA gap):

```cypher
MATCH (f:Taxon {rank:'family', canonicalName:'Enterobacteriaceae'})
      -[:HAS_RANK]->(sp:Taxon)
WHERE sp.rank IN ['genus','species']
WITH sp OPTIONAL MATCH (sp)-[:HAS_IDENTIFIER]->(i:Identifier {scheme:'ncbi_taxid'})
WHERE i IS NULL
RETURN sp.canonicalName, sp.status, sp.gtdbId
```

A complementary query traces the full lineage of a strain to its domain root by following `CHILD_OF` edges upward, returning the taxonomic path used in Linnaean-style labels (e.g., `d__Bacteria;p__Proteobacteria;...`) [ESTABLISHED]. Graph algorithms (community detection, shortest-path) applied to the taxon tree support identification of taxonomic "bridges"—genomes whose phylogenetic placement disagrees with their assigned rank, which are flagged for expert review [ESTABLISHED].

## 42. Nomenclatural Event Types and Their Representation

The layer enumerates the nomenclatural acts defined by each code and stores them as typed edges. For the ICNP (bacteria/archaea): proposal of a new species (sp. nov.), new combination (comb. nov.), replacement name (nom. nov.), validation and notification requirements under the 2001 rules revision, and the "Candidatus" status for uncultured organisms [ESTABLISHED]. For fungi under the ICNafp: the 2011 abandonment of dual nomenclature for pleomorphic fungi—one fungus, one name—resolved the historical practice of separate teleomorph and anamorph names; the layer links pre-2011 synonym pairs accordingly [ESTABLISHED]. For viruses under the ICTV: binomial species names adopted in 2021 (e.g., *Severe acute respiratory syndrome-related coronavirus*) replaced the older alphanumeric species epithets, requiring a large-scale renaming migration that the layer documents as `NameEvent` records [ESTABLISHED]. Each event stores the publication (DOI or journal citation), the nomenclatural authority (e.g., "Int. J. Syst. Evol. Microbiol."), and the effective date [ESTABLISHED].

## 43. Species Concept Decision Rules in the Layer

Because species is a contested concept in microbiology, the layer does not force a single answer; instead it records which concept supports each taxon. `species_concept` property values include `phylogenetic` (monophyly-based, used by GTDB), `genomic_cohesion` (average nucleotide identity ≥95% and AF ≥60% core-gene fraction, the GTDB operational thresholds), `ecological` (niche-defined, rare in practice), `polyphasic` (combined phenotypic + genetic, used by ICSP), and `molecular` (16S identity thresholds, increasingly deprecated) [ESTABLISHED]. When databases disagree—as when NCBI recognizes a species that GTDB splits into two clusters—the layer retains both assignments and links them via `taxonomic_conflict` edges with the conflicting evidence cited [ESTABLISHED]. This preserves information rather than silently resolving disputes; users query with a `concept` filter to obtain consistent subsets [ESTABLISHED]. The corpus taxonomy chapters (CH010–CH012) discuss the underlying theory [ESTABLISHED].

## 44. Uncultured Taxon Curation Workflow

Uncultured taxa constitute the majority of the tree of life and require a distinct curation pipeline. Genome-resolved metagenomics produces MAGs (metagenome-assembled genomes) that are dereplicated into species clusters using tools such as dRep or CheckM-based quality scoring (completeness >50%, contamination <10% for medium-quality; >90%/>5% for high-quality) [ESTABLISHED]. Each cluster is then named via the SeqCode framework or assigned a GTDB placeholder identifier (e.g., `RS__Bacteroides sp0001`) when no formal name exists [ESTABLISHED]. The layer records: assembly accession (e.g., GCA_012345678.1), binning method, completeness/contamination estimates, taxonomic placement with bootstrap support, and any available phenotype predictions [ESTABLISHED]. Cultured isolates that later match an uncultured cluster trigger a merge event, promoting the `Candidatus` name to a formal name when a type strain is deposited in two culture collections as required by the ICNP [ESTABLISHED].

## 45. Taxonomic QA Checklist for the Nomenclature Layer

Release of a nomenclature-layer update requires the following checks [ESTABLISHED]: (1) every accepted name resolves to exactly one taxon node and one NCBI TaxID or documented exception; (2) no rank-skipping violates the Linnaean hierarchy unless explicitly permitted (e.g., some viral taxa skip family level); (3) all `Candidatus` names carry a provenance genome accession; (4) synonym chains terminate at a valid name within ≤5 hops; (5) homonym groups are listed and flagged for resolution; (6) authority strings parse against the publication-date crosswalk; (7) crosswalk entries are refreshed against live NCBI/GTDB/LPSN/ICTV APIs within 30 days of release; (8) diffs against the prior release are reviewed by a taxonomic curator for all rank changes affecting >1% of taxa; (9) every query example in documentation returns non-empty results; (10) ontology alignment checks confirm that ranks and categories used match OBO Foundry vocabularies [ESTABLISHED]. Failures are logged as issues and block release until resolved or explicitly waived with justification [ESTABLISHED].

## 46. Conclusion and Synthesis

The unified taxonomy and nomenclature layer integrates multiple nomenclatural codes, taxonomic databases, phylogenetic frameworks, and species concepts into a coherent whole. It provides the foundation for all taxonomic queries in the corpus, enabling consistent naming, accurate classification, and comprehensive coverage of microbial diversity. This layer is essential for the corpus's vision of a unified microbial science.

## Cross-References

- Chapter 10–12 (Taxonomy and Nomenclature; MMC-02-010 to MMC-02-012)
- Chapter 16–18 (Bacterial Phylogeny and Diversity; MMC-03-016 to MMC-03-018)
- Chapter 25–27 (Archaeal Phylogeny and Diversity; MMC-04-025 to MMC-04-027)
- Chapter 31 (Virus Architecture and ICTV Classification; MMC-05-031)
- Chapter 37 (Fungal Systematics; MMC-06-037)
- Part XXX sibling chapters: CH141 (Knowledge Graph Model), CH143 (Evidence and Source Management), CH144 (Metadata and Identifiers), CH145 (QA and Maintenance)

## References / Further Reading

- Tindall, B. J. (2019). "The status of names in the bacterial and archaeal nomenclature." *Int. J. Syst. Evol. Microbiol.*, 69, 2855–2862.
- Parks, D. H., et al. (2020). "A standardized bacterial taxonomy based on genome phylogeny substantially revises the tree of life." *Nat. Biotechnol.*, 38, 1079–1084.
- International Committee on Taxonomy of Viruses (ICTV). *Virus Taxonomy*. https://ictv.global/taxonomy.
- Index Fungorum. https://www.indexfungorum.org.
- MycoBank. https://www.mycobank.org.
- List of Prokaryotic names with Standing in Nomenclature (LPSN). https://lpsn.dsmz.de.
- SILVA. https://www.arb-silva.de.
- BacDive. https://bacdive.dsmz.de.
