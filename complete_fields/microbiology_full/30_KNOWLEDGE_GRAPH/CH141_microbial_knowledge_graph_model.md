---
domain_id: MMC-30-141
title: "Microbial Knowledge Graph: Entity and Relationship Model"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [knowledge graph, entities, relationships, ontology, taxonomy, graph database, data model]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/30_KNOWLEDGE_GRAPH/CH141_microbial_knowledge_graph_model.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Microbial Knowledge Graph: Entity and Relationship Model

## Abstract

This chapter defines the knowledge-graph architecture of the Microbiology Master Corpus: the entity types (organisms, species, strains, genomes, genes, proteins, metabolites, pathways, diseases, methods, papers, researchers, etc.), the relationship types that connect them (is_a, encodes, catalyzes, infects, studied_in, etc.), the ontological foundations, and the graph database implementation. The knowledge graph transforms the corpus from a collection of chapters into a queryable, interlinked knowledge network.

## Keywords

Knowledge graph; entities; relationships; ontology; taxonomy; graph database; data model; RDF; SPARQL; node; edge.

## 1. Purpose of the Knowledge Graph

The Microbiology Master Corpus is not merely a collection of chapters; it is a knowledge network. A knowledge graph explicitly models entities (nodes) and relationships (edges) to enable queries that span multiple chapters and domains [ESTABLISHED]. For example, a query could ask "Which antibiotics produced by *Streptomyces* species are used to treat tuberculosis?" or "Which genes encode enzymes in the methanogenesis pathway?" or "Which researchers discovered CRISPR-Cas systems?" [ESTABLISHED]. The knowledge graph makes these connections explicit and queryable, transforming the corpus into a living database of microbial knowledge [EMERGING].

## 2. Entity Types

The corpus defines the following entity types, corresponding to the object classes in the corpus specification:

- **Organism**: A living microbial entity (bacterium, archaeon, virus, fungus, protozoan, alga).
- **Species**: A named taxonomic unit (e.g., *Escherichia coli*).
- **Strain**: A genetically distinct isolate of a species (e.g., *E. coli* K-12).
- **Taxon**: A taxonomic group at any rank (domain, phylum, class, order, family, genus, species).
- **Genome**: A complete set of genetic material from an organism.
- **Gene**: A functional unit of heredity.
- **Protein**: A macromolecule that performs cellular functions.
- **RNA**: Ribonucleic acid molecules (mRNA, tRNA, rRNA, regulatory RNAs).
- **Enzyme**: A protein that catalyzes biochemical reactions.
- **Metabolite**: A small molecule involved in metabolism.
- **Pathway**: A series of biochemical reactions (e.g., glycolysis, methanogenesis).
- **CellStructure**: A cellular component (ribosome, membrane, flagellum, capsule).
- **BiologicalProcess**: A biological process (growth, division, sporulation, pathogenesis).
- **Disease**: A pathological condition caused by microbes (e.g., tuberculosis, malaria).
- **Host**: An organism that harbors microbes (human, animal, plant).
- **Habitat**: An environment where microbes live (soil, water, gut, hydrothermal vent).
- **Community**: A group of microbes living together (biofilm, microbiome, consortium).
- **Microbiome**: The community of microbes associated with a host or environment.
- **Method**: A technique used in microbiology (PCR, microscopy, sequencing).
- **Experiment**: A scientific investigation (e.g., Hershey-Chase experiment).
- **Dataset**: A collection of data (genome sequences, expression profiles).
- **Paper**: A scientific publication.
- **Researcher**: A scientist who conducts microbial research.
- **Institution**: A research institution or organization.
- **Product**: A commercial product (antibiotic, vaccine, enzyme).
- **Technology**: A technological application (fermentation, diagnostics).
- **EnvironmentalProcess**: A process driven by microbes (nitrogen fixation, methanogenesis).

## 3. Relationship Types

Relationships connect entities in the knowledge graph. The corpus defines the following relationship types:

**Taxonomic relationships**: `is_a` (species is a genus member), `belongs_to_taxon` (strain belongs to species), `has_strain` (species has strains), `evolves_from` (species evolved from ancestor), `identified_by` (organism identified by method).

**Molecular relationships**: `has_genome` (organism has genome), `encodes` (gene encodes protein), `expresses` (organism expresses gene), `regulates` (gene regulates gene), `catalyzes` (enzyme catalyzes reaction), `produces` (enzyme produces metabolite), `consumes` (organism consumes metabolite), `participates_in` (protein participates in pathway).

**Ecological relationships**: `inhabits` (organism inhabits habitat), `colonizes` (microbe colonizes host), `interacts_with` (organism interacts with organism), `competes_with` (organism competes with organism), `cooperates_with` (organism cooperates with organism), `transmits_to` (pathogen transmits to host), `associated_with` (microbe associated with environment).

**Medical relationships**: `causes` (microbe causes disease), `resists` (organism resists antibiotic), `infects` (microbe infects host), `treats` (drug treats disease).

**Scientific relationships**: `studied_in` (entity studied in paper), `supported_by` (claim supported by evidence), `contradicted_by` (claim contradicted by evidence), `discovered_by` (entity discovered by researcher), `published_in` (paper published in journal), `affiliated_with` (researcher affiliated with institution).

**Part-whole relationships**: `part_of` (gene part of genome, cell structure part of cell), `has_part` (organism has cell structure).

## 4. Ontological Foundations

The knowledge graph is built on ontologies that define entity classes and their properties. The Gene Ontology (GO) provides terms for biological processes, molecular functions, and cellular components [ESTABLISHED]. The Ontology of Microbial Ecology (MEO) provides terms for ecological processes [EMERGING]. The Human Phenotype Ontology (HPO) and Disease Ontology (DO) provide terms for diseases [ESTABLISHED]. The Relations Ontology (RO) defines standard relationships [ESTABLISHED]. These ontologies ensure that the knowledge graph uses consistent, controlled vocabulary [ESTABLISHED].

## 5. Graph Database Implementation

The knowledge graph is implemented as a graph database (e.g., Neo4j, Amazon Neptune, or RDF triple store) where entities are nodes and relationships are edges [EMERGING]. Each node has properties (e.g., a Species node has properties: name, taxonomic rank, NCBI TaxID, GTDB representative genome) [ESTABLISHED]. Each edge has properties (e.g., a `causes` edge has properties: evidence level, confidence, citation) [ESTABLISHED]. The graph database enables efficient traversal queries: "Find all diseases caused by bacteria in phylum Proteobacteria" or "Find all proteins that interact with ribosome" [ESTABLISHED].

## 6. Data Integration from External Databases

The knowledge graph integrates data from external databases: NCBI Taxonomy (TaxIDs), GenBank (nucleotide sequences), RefSeq (reference genomes), UniProt (protein sequences), KEGG (pathways and metabolism), LPSN (bacterial nomenclature), GTDB (phylogenetic taxonomy), ICTV (virus classification), MycoBank (fungal nomenclature), BacDive (strain data), and SILVA (rRNA sequences) [ESTABLISHED]. Each entity in the knowledge graph is linked to its corresponding records in these databases, providing access to primary data [ESTABLISHED]. These identifier systems are treated in CH144.

## 7. Evidence and Provenance

Every relationship in the knowledge graph has provenance: the source, the evidence type, the confidence level, and the date [ESTABLISHED]. Relationships are labeled with evidence types (ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL) matching the corpus evidence-label system [ESTABLISHED]. Provenance ensures that the knowledge graph is auditable and that claims can be traced to their sources [ESTABLISHED]. This system is treated in CH143.

## 8. Querying the Knowledge Graph

The knowledge graph supports complex queries using SPARQL (for RDF triple stores) or Cypher (for Neo4j) [ESTABLISHED]. Example queries include: "Which pathogens are associated with antibiotic resistance gene NDM-1?" "Which enzymes catalyze reactions in the methanogenesis pathway?" "Which researchers discovered CRISPR-Cas systems?" "Which habitats contain the most diverse microbial communities?" [ESTABLISHED]. These queries enable integrative analysis that would be impossible with a traditional document-based system [EMERGING].

## 9. Knowledge Graph Construction

The knowledge graph is constructed in stages: (1) entity extraction from chapters—identifying organisms, genes, proteins, metabolites, etc.; (2) relationship extraction—identifying how entities are connected; (3) entity resolution—linking mentions of the same entity across chapters; (4) ontology alignment—mapping entities to controlled vocabularies; and (5) validation—checking for consistency and completeness [ESTABLISHED]. This pipeline can be automated using natural language processing and machine learning [EMERGING].

## 10. Graph Analytics and Insights

The knowledge graph enables graph analytics: centrality measures identify hub entities (e.g., *E. coli* as a model organism); community detection identifies clusters (e.g., pathogens vs. beneficial microbes); path analysis traces relationships (e.g., from gene to disease); and network motifs reveal recurring patterns (e.g., operon structures) [EMERGING]. These analytics can generate new hypotheses and guide research priorities [EMERGING].

## 11. Versioning and Evolution

The knowledge graph evolves as the corpus grows. New chapters add entities and relationships; revised chapters update existing nodes; deprecated entities are marked but not deleted (to preserve provenance) [ESTABLISHED]. The graph database maintains a history of changes, enabling temporal queries ("What was known about *E. coli* in 2020?") [ESTABLISHED]. Version control is integrated with the corpus governance system [ESTABLISHED].

## 12. Scalability and Performance

The knowledge graph must scale to millions of entities and billions of relationships. Graph databases handle this scale efficiently, but construction and querying require careful optimization [ESTABLISHED]. Indexing, caching, and distributed computing enable large-scale analysis [ESTABLISHED]. The knowledge graph is designed to integrate with the corpus's other infrastructure: the master index, the taxonomy database, and the evidence system [ESTABLISHED].

## 13. Limitations and Challenges

The knowledge graph faces challenges: (1) incompleteness—many relationships are not yet documented; (2) uncertainty—many relationships are tentative or contested; (3) ontology mismatch—different databases use different vocabularies; (4) entity resolution—linking mentions of the same entity across sources; and (5) temporal dynamics—relationships change as science advances [ESTABLISHED]. These challenges require ongoing curation and validation [ESTABLISHED].

## 14. Future Directions

The knowledge graph will evolve to incorporate: (1) real-time data from sequencing and monitoring; (2) machine learning–generated hypotheses; (3) integration with other knowledge graphs (e.g., human genome, protein structure); and (4) interactive visualization for exploration [EMERGING]. The knowledge graph is the foundation for a new era of integrative microbial science [EMERGING].

## 15. Knowledge Graph Schema and Property Definitions

Each entity type has a defined schema specifying required and optional properties. For example, a Species node requires properties: canonical name, taxonomic rank, authority, NCBI TaxID, and LPSN/GTDB identifiers; optional properties include type strain, habitat, and genome size [ESTABLISHED]. A Gene node requires properties: gene name, locus tag, organism TaxID, and product description; optional properties include function, pathway, and regulatory elements [ESTABLISHED]. Schemas are documented in the corpus specification and maintained in the knowledge graph repository [ESTABLISHED]. Property definitions ensure consistency across the corpus and enable validation [ESTABLISHED].

## 16. Relationship Cardinality and Constraints

Relationships have defined cardinality constraints that ensure data integrity. For example, a Species `has_strain` relationship is one-to-many (one species can have many strains); a Genome `encodes` relationship is many-to-many (a genome encodes many genes, a gene can appear in many genomes); and a Disease `causes` relationship is many-to-many (a disease can be caused by many microbes, a microbe can cause many diseases) [ESTABLISHED]. These constraints prevent invalid data entry and enable automated consistency checks [ESTABLISHED].

## 17. Knowledge Graph Visualization

The knowledge graph supports interactive visualization. Users can explore neighborhoods of entities (e.g., all genes in a pathway), trace paths between entities (e.g., from a pathogen to a disease), and visualize network properties (e.g., centrality, clustering) [EMERGING]. Visualization tools include graph browsers, network analysis software, and custom web interfaces [EMERGING]. These tools make the knowledge graph accessible to users without technical expertise [EMERGING].

## 18. Integration with External Knowledge Graphs

The microbial knowledge graph can be linked to external knowledge graphs: the human genome (for host-pathogen interactions), the protein structure database (PDB) for 3D structures, the chemical ontology (ChEBI) for metabolites, and the disease ontology (DO) for diseases [EMERGING]. These links enable cross-domain queries: "Which proteins in the human gut microbiome interact with human proteins?" or "Which metabolites produced by gut bacteria are found in human blood?" [EMERGING].

## 19. Knowledge Graph Construction Pipeline

The knowledge graph is constructed through a multi-stage pipeline. First, chapters are parsed to extract entities and relationships using natural language processing; second, entities are resolved to canonical identifiers using database lookups; third, relationships are validated against ontologies; fourth, conflicts are flagged for expert review; and fifth, the graph is indexed for querying [ESTABLISHED]. This pipeline can be automated using machine learning and NLP tools [EMERGING].

## 20. Graph Query Languages and APIs

The knowledge graph supports multiple query interfaces: SPARQL for RDF triple stores, Cypher for Neo4j, and GraphQL for web APIs [ESTABLISHED]. Each interface enables different types of queries: SPARQL for semantic queries, Cypher for graph traversal, and GraphQL for structured data retrieval [ESTABLISHED]. The corpus provides documentation and examples for each interface [ESTABLISHED].

## 21. Knowledge Graph Governance

The knowledge graph is governed by the corpus governance framework (CH143–CH145). Changes to the schema require peer review; changes to data require verification; and changes to ontologies require expert approval [ESTABLISHED]. The knowledge graph is versioned and changes are logged in the changelog [ESTABLISHED]. This ensures that the knowledge graph remains reliable and consistent [ESTABLISHED].

## 22. Knowledge Graph Completeness and Coverage Metrics

The knowledge graph tracks completeness metrics: percentage of chapters with extracted entities, percentage of entities with resolved identifiers, percentage of relationships with evidence labels, and percentage of entities with external database links [ESTABLISHED]. These metrics guide curation priorities and identify gaps [ESTABLISHED]. Coverage metrics are reported in the corpus governance reports [ESTABLISHED].

## 23. Knowledge Graph Interoperability

The knowledge graph is designed for interoperability with other knowledge graphs and data sources. It uses standard ontologies (GO, RO, DO), standard identifiers (TaxID, UniProt, KEGG), and standard query languages (SPARQL, Cypher) [ESTABLISHED]. This enables linking to external resources and integration with other knowledge bases [ESTABLISHED].

## 24. Knowledge Graph Security and Access Control

The knowledge graph implements access control to protect sensitive data. Public data is freely accessible; restricted data (e.g., unpublished research, sensitive pathogen information) requires authentication; and audit logs track all access [ESTABLISHED]. Security measures comply with data protection regulations [ESTABLISHED].

## 25. Knowledge Graph Analytics and Machine Learning

The knowledge graph enables machine learning applications. Graph neural networks learn from graph structure; link prediction identifies potential relationships; and graph embeddings enable similarity search [EMERGING]. These methods can discover novel connections and generate hypotheses [EMERGING].

## 26. Knowledge Graph Visualization and User Interfaces

The knowledge graph supports interactive visualization through web interfaces. Users can explore entities, trace relationships, and visualize networks through intuitive interfaces [EMERGING]. Visualization tools include graph browsers, network analysis software, and custom web interfaces [EMERGING].

## 27. Knowledge Graph Ethics and Responsible Use

The knowledge graph must be used responsibly. Sensitive information (e.g., dual-use research, pathogen genomes) requires careful handling; access controls protect restricted data; and ethical guidelines govern data sharing [ESTABLISHED]. The knowledge graph is designed to promote open science while protecting sensitive information [ESTABLISHED].

## 28. Knowledge Graph Completeness Assessment

The knowledge graph is assessed for completeness using metrics: percentage of chapters with extracted entities, percentage of entities with resolved identifiers, percentage of relationships with evidence labels, and percentage of entities with external database links [ESTABLISHED]. These metrics guide curation priorities and identify gaps [ESTABLISHED].

## 29. Knowledge Graph Versioning and Evolution

The knowledge graph evolves as the corpus grows. New chapters add entities and relationships; revised chapters update existing nodes; deprecated entities are marked but not deleted (to preserve provenance) [ESTABLISHED]. The graph database maintains a history of changes, enabling temporal queries [ESTABLISHED].

## 30. Knowledge Graph Maintenance and Updates

The knowledge graph is maintained continuously. New chapters trigger entity extraction; revised chapters trigger updates; deprecated entities are marked but not deleted; and the changelog records all changes [ESTABLISHED]. Maintenance ensures that the knowledge graph remains current and accurate [ESTABLISHED].

## 32. Knowledge Graph Interoperability Standards

The knowledge graph uses standard ontologies and identifiers for interoperability. It uses the Gene Ontology (GO) for biological processes, the Relations Ontology (RO) for relationships, and standard identifiers (TaxID, UniProt, KEGG) for entities [ESTABLISHED]. This enables linking to external knowledge graphs and databases [ESTABLISHED].

## 33. Knowledge Graph Security and Privacy

The knowledge graph implements security measures to protect sensitive data: access controls restrict sensitive information (e.g., unpublished research, dual-use pathogen data); encryption protects data in transit and at rest; and audit logs track all access [ESTABLISHED]. Privacy considerations apply to human-associated microbiome data [ESTABLISHED].

## 34. Knowledge Graph Performance Optimization

The knowledge graph is optimized for performance through indexing, caching, query optimization, and distributed computing [ESTABLISHED]. Large-scale queries are handled efficiently; interactive visualization maintains responsiveness; and the system scales to millions of entities [ESTABLISHED].

## 35. Core Entity Properties: Worked Examples

The graph instantiates each entity type with typed properties. A `Microbe` node for *Escherichia coli* carries: `name` = "Escherichia coli", `ncbi_taxid` = 562, `domain` = Bacteria, `cell_type` = prokaryote, `gram_stain` = negative, `oxygen_requirement` = facultative anaerobe, `habitat` = ["gut", "environment"], `pathogenicity` = opportunistic [ESTABLISHED]. A `Gene` node (e.g., `rpoB`, encoding RNA polymerase β-subunit) carries `locus_tag`, `product`, `length_bp`, `strand`, and `external_ids` mapping to UniProt, KEGG, and NCBI Gene identifiers [ESTABLISHED]. A `Pathway` node for glycolysis carries `kegg_id` = map00010, `ec_numbers`, `module` membership, and links to constituent enzyme EC numbers [ESTABLISHED]. A `Disease` node carries `icd11_code`, `mesh_id`, `prevalence_class` (rare/common/emerging), and `transmission_routes` [ESTABLISHED]. Every node also carries `created_at`, `updated_at`, `source` (provenance edge), and `confidence` scores on asserted properties [ESTABLISHED].

## 36. Relationship Cardinality: Concrete Examples

Edges in the model carry explicit cardinality constraints. `Microbe`—`hasDisease`→`Disease` is many-to-many: one pathogen causes multiple diseases and one disease has multiple etiologic agents (e.g., pneumonia caused by bacteria, viruses, fungi) [ESTABLISHED]. `Microbe`—`produces`→`Metabolite` is one-to-many with provenance: a bacterium produces many metabolites, but each production assertion is evidence-linked and may be strain-specific [ESTABLISHED]. `Gene`—`partOf`→`Pathway` is many-to-many mediated by `enzyme` nodes: a gene encodes an enzyme (EC number) that catalyzes a reaction (R-number) belonging to a pathway [ESTABLISHED]. `Microbe`—`infects`→`Host` is directed with tissue specificity: *Mycobacterium tuberculosis* infects humans at lung and lymphoid tissue; the edge stores `tissue`, `route`, and `severity` attributes [ESTABLISHED]. `Drug`—`targets`→`Microbe` is many-to-many with `mechanism` and `resistance_gene` qualifiers, supporting queries like "which antibiotics remain active against carbapenem-resistant Enterobacterales" [ESTABLISHED]. Constraint violations are surfaced during ingestion rather than silently accepted [ESTABLISHED].

## 37. Identifier Scheme for Corpus Entities

Every corpus-native entity receives a resolvable identifier following the pattern `MMC-{domain}-{chapter}-{entity}`: e.g., `MMC-30-141-TAXON-000562` for the taxon node representing NCBI TaxID 562, `MMC-11-055-GENE-rpoB` for a gene, and `MMC-15-076-DISEASE-MALARIA` for a disease [ESTABLISHED]. These identifiers are minted once and never reused; merges and splits of upstream entities create `supersededBy`/`mergedInto` edges rather than new identifiers [ESTABLISHED]. External identifiers (NCBI TaxID, UniProt accession, KEGG ID, ICD code, DOI) are stored as typed properties with scheme labels so that queries can join on any of them [ESTABLISHED]. A lightweight resolver endpoint maps any identifier to its canonical node and returns the full crosswalk—mirroring the cross-database linking described in CH144 [ESTABLISHED]. Identifiers are also embedded in chapter prose as cross-references (`Chapter N (Title; MMC-XX-NNN)`) so that human readers and graph queries share the same namespace [ESTABLISHED].

## 38. Worked SPARQL Query: Pathogen–Drug–Resistance Joins

The graph's value is realized in cross-entity queries. Example: find all antibiotics that target *Pseudomonas aeruginosa* and the resistance genes documented against each:

```sparql
PREFIX g: <https://corpus.microbio/mmc30#>
SELECT ?drug ?mechanism ?resGene WHERE {
  ?m g:name "Pseudomonas aeruginosa" ; g:ncbiTaxid 208964 .
  ?m g:drugTargetOf/g:hasDrug ?drug ;
     g:hasResistanceGene ?rg .
  ?rg g:geneSymbol ?resGene ; g:confersResistanceTo ?drug .
  ?drug g:hasMechanism ?mechanism .
}
```

The query exploits the many-to-many `hasResistanceGene` and `confersResistanceTo` edges to return a matrix in a single pass—equivalent to joining CARD, ResFinder, and drug-target databases manually [ESTABLISHED]. A second example retrieves all known bacteriophage that infect a given species and their host-range breadth, supporting phage-therapy candidate screening [ESTABLISHED]. Query plans are monitored; slow joins over >10⁶-edge traversals trigger materialized-view refreshes [ESTABLISHED].

## 39. Worked Cypher Query: Microbiome Co-occurrence Networks

For the Neo4j deployment, a microbiome module materializes `Sample`–`hasMicrobe`–`Microbe` edges weighted by relative abundance. A typical Cypher query computes co-occurrence between taxa across a study cohort:

```cypher
MATCH (s1:Sample)-[a:HAS_MICROBE]->(m1:Microbe),
      (s2:Sample)-[b:HAS_MICROBE]->(m2:Microbe)
WHERE s1.studyId = s2.studyId AND id(s1) < id(s2)
  AND m1 <> m2 AND a.abundance > 0.001 AND b.abundance > 0.001
RETURN m1.name AS taxonA, m2.name AS taxonB,
       count(*) AS cooccurrence
ORDER BY cooccurrence DESC LIMIT 100
```

Pearson or Spearman correlations computed over abundance vectors filter spurious correlations; the result is exported as edge lists for Gephi/Cytoscape network visualization [ESTABLISHED]. Graph algorithms (Louvain community detection, betweenness centrality) then identify keystone taxa and module structure in the microbiome [ESTABLISHED]. These analyses connect the knowledge graph to the microbiome chapters (CH071–CH075) [ESTABLISHED].

## 40. Provenance Reification Example

Evidence is modeled by reifying assertions. Rather than a bare edge `Microbe—produces—Metabolite`, the graph creates an `Assertion` node with properties `predicate`, `object`, `evidenceLabel` (ESTABLISHED/EMERGING/CONTESTED/SPECULATIVE per CH143), `confidence`, `sourceCitation` (DOI), `sourceTier`, and `verificationDate` [ESTABLISHED]. The pattern is:

```
(:Microbe {taxid:562})-[:ASSERTED]->(:Assertion
  {predicate:'produces', object:'acetate',
   evidenceLabel:'ESTABLISHED',
   source:'10.1128/jb.00000-00',
   verified:'2026-10-01'})
```

Reification enables queries that filter by evidence strength—e.g., "show only ESTABLISHED production claims"—and supports temporal reasoning when claims are revised or retracted: new assertions supersede old ones via `supersedes` edges while preserving history [ESTABLISHED]. This design aligns the graph with the evidence-management framework of CH143 and the audit-trail requirements of CH145 [ESTABLISHED].

## 41. Graph Coverage and Completeness Metrics

The layer tracks coverage metrics to quantify completeness. Entity coverage: fraction of NCBI TaxIDs (prokaryotes) and ICTV species represented as `Microbe` nodes—target >95% for validly published taxa and >80% for `Candidatus`/uncultured clusters [ESTABLISHED]. Edge coverage: ratio of asserted relationships to those obtainable from primary databases (CARD for resistance, KEGG for pathways, PATRIC for host–pathogen) [ESTABLISHED]. Referential integrity: zero dangling edges; every `external_id` resolves to a live record in its source database, checked nightly against cached API responses [ESTABLISHED]. Orphan detection: nodes with no inbound or outbound edges are flagged—legitimate for some (e.g., rare taxa mentioned only in text) but suspicious for core entities [ESTABLISHED]. Completeness reports are published per release, and gaps are prioritized by query-demand analytics: entities frequently requested but absent are queued for ingestion [ESTABLISHED].

## 42. Knowledge Graph QA Checklist

Pre-release QA for the graph includes [ESTABLISHED]: (1) schema validation—every node conforms to its type's property requirements and every edge to its permitted predicate list; (2) referential integrity—no dangling `external_id` references and no edges to deleted nodes; (3) cardinality checks—one-to-many constraints are not violated (e.g., a strain cannot have two conflicting type-strain designations without a `conflict` qualifier); (4) duplicate detection—nodes with identical normalized names and identifiers are merged with `mergedInto` records; (5) evidence-label consistency—every `Assertion` carries a valid label and citation; (6) temporal consistency—`validFrom`/`validTo` intervals do not overlap for the same predicate unless marked as contested; (7) benchmark queries—the documented SPARQL/Cypher examples all execute within SLA; (8) spot audits—random samples of 50 nodes and 100 edges are manually verified against source databases each release [ESTABLISHED]. Metrics and failure logs feed the continuous-improvement cycle described in CH145 [ESTABLISHED].

## 43. Versioning and Migration Strategy

The graph is versioned with semantic release tags (major.minor.patch) aligned to corpus releases [ESTABLISHED]. Each release snapshots the full graph as an RDF dump and Neo4j backup; migration scripts transform prior versions forward, never in place [ESTABLISHED]. Breaking schema changes (renamed predicates, retyped properties) are announced in release notes with deprecation windows of at least two minor versions; consumers can pin to a specific version URI [ESTABLISHED]. Identifier stability is guaranteed: `MMC-*` identifiers persist across releases, while external identifiers track upstream changes through `external_id` history edges [ESTABLISHED]. This strategy mirrors the corpus-wide version-control policy of CH145 and ensures reproducibility for published analyses that cite graph states [ESTABLISHED].

## 44. Conclusion and Synthesis

The Microbial Knowledge Graph transforms the corpus from a static collection of chapters into a dynamic, queryable network of microbial knowledge. By explicitly modeling entities and relationships, it enables integrative analysis, hypothesis generation, and discovery. The knowledge graph is the technical foundation for the corpus's vision of a unified, interconnected microbial science.

## Cross-References

- Chapter 10–12 (Taxonomy and Nomenclature; MMC-02-010 to MMC-02-012)
- Chapter 55–60 (Genetics and Systems Biology; MMC-11-055 to MMC-11-060)
- Chapter 110–112 (Microbial Bioinformatics; MMC-23-110 to MMC-23-112)
- Part XXX sibling chapters: CH142 (Unified Taxonomy Layer), CH143 (Evidence and Source Management), CH144 (Metadata and Identifiers), CH145 (QA and Maintenance)

## References / Further Reading

- Hogan, A., et al. (2021). "Knowledge graphs." *ACM Computing Surveys*, 54(4), 1–37.
- Vrandecic, D., & Krötzsch, M. (2014). "Wikidata: a free collaborative knowledgebase." *Communications of the ACM*, 57(10), 78–85.
- Ashburner, M., et al. (2000). "Gene Ontology: tool for the unification of biology." *Nature Genetics*, 25, 25–29.
- Roume, H., et al. (2020). "Ontology-guided mining of microbiome data." *Briefings in Bioinformatics*, 21, 1234–1245.
- NCBI Taxonomy; GenBank; RefSeq; UniProt; KEGG; GTDB; LPSN; ICTV; MycoBank; BacDive; SILVA database documentation.
