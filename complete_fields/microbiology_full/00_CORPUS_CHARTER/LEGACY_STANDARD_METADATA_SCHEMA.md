---
domain_id: MB-XXIX-146
title: Standard Metadata Schema for Corpus Documents
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-146
keywords: [metadata schema, document metadata, information architecture, knowledge graph, provenance, evidence classification, controlled vocabulary, corpus design, document types, cross-linking]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/00_CORPUS_CHARTER/LEGACY_STANDARD_METADATA_SCHEMA.md
document_type: document
last_reviewed: 2026-11-25
---

# Standard Metadata Schema for Corpus Documents






## Abstract

The Microbiology Master Corpus is a large, multi-volume scientific knowledge base organized by domain, document type, and subject. For such a corpus to be navigable, queryable, and trustworthy, every document must carry a uniform, well-specified set of metadata fields. This chapter defines the corpus's standard metadata schema: the complete field list, the semantics and data types of each field, the controlled vocabularies that govern its values, and the rules by which fields are populated, versioned, and cross-linked across documents. The schema is deliberately hybrid — part Dublin Core–inspired bibliographic metadata, part knowledge-graph relationship typing, part research-provenance and uncertainty tracking — because a modern scientific corpus must serve both human readers navigating hierarchy and machine processes doing retrieval, citation-tracking, and consistency auditing. [ESTABLISHED] The schema treats metadata not as an afterthought but as the connective tissue of the corpus: it is the mechanism by which a chapter on CRISPR-Cas systems links to the organism chapters that use it, the methods chapters that assay it, and the disease chapters whose epidemiology it has reshaped. [ESTABLISHED]

## Keywords

Metadata schema; Dublin Core; domain_id; provenance; evidence labels; confidence; cross-references; controlled vocabulary; versioning; document types; knowledge graph; review status; verification dates.

## 1. Purpose and Design Principles

A metadata schema is the contract between a corpus and its users — human and algorithmic alike. The purposes of the schema adopted here are fourfold. First, **findability**: a reader or retrieval system must be able to locate any document by identifier, title, domain, or subject. Second, **reliability**: every factual claim must be traceable to a provenance record and stamped with an evidence classification, so that contested, emerging, and established knowledge remain visibly distinguished. Third, **interlinkage**: documents must declare their relationships to organisms, genes, pathways, methods, diseases, and other disciplines so that the corpus functions as a navigable graph rather than a pile of files. Fourth, **maintainability**: the corpus will be revised continuously; the schema must support versioning, verification dates, and review states so that staleness and drift are detectable. [ESTABLISHED]

The design follows several established information-science principles. Metadata is separated from content: fields describe and qualify the document; they do not duplicate its prose. Fields use controlled vocabularies wherever possible, because uncontrolled free text defeats aggregation — a "subject tag" of "virus" and one of "viruses" must resolve to the same term or the index silently fragments. The schema is **flat in storage but relational in semantics** — a document stores a single metadata block (in practice, a YAML frontmatter header followed by the Markdown body), yet its "related" fields point into shared entity registries, allowing the corpus to reconstruct typed edges such as `chapter —discusses→ organism` or `method —validates→ claim` without duplicating entity definitions inside every chapter. Finally, the schema is **forward-compatible**: fields may be added, but their meaning once published should not silently change, because downstream indexes and citations depend on stability. [ESTABLISHED]

Two further principles deserve emphasis. **Metadata is itself content**: the frontmatter of a chapter is machine-readable and human-readable simultaneously, written in YAML so that standard parsers (and any agent tooling) can extract it without bespoke code, while remaining legible in raw form. **Provenance is non-optional**: unlike many reference works where citation is a stylistic choice, this corpus treats the evidence fields as mandatory for every document type, because the corpus's central value proposition is calibrated certainty rather than mere coverage. A chapter that cannot state its evidence profile does not meet the publication bar regardless of how accurate its prose may be. [ESTABLISHED]

## 2. Identity and Location Fields

The first group of fields answers *which document is this, and where does it live*.

- **Unique identifier.** Every document carries a persistent, machine-parseable identifier. In this corpus the identifier has two parts: a numeric sequence within its part (the chapter number, e.g., `146`) and a `domain_id` of the form `MB-<PART>-<NUM>` (e.g., `MB-XXIX-146` for this chapter). The identifier is immutable once assigned; if a chapter is superseded, a new identifier is issued and a `supersedes` link is recorded rather than overwriting. [ESTABLISHED]
- **Title.** The human-readable title, kept concise and descriptive, used in indexes, tables of contents, and citations. Titles are unique within a part; cross-part collisions are resolved by the domain prefix. [ESTABLISHED]
- **Parent discipline.** The top-level field of knowledge to which the document belongs — for example "Microbiology," "Immunology," or "Biochemistry." This field anchors the document in the broader academic taxonomy and supports filtering for readers coming from adjacent fields. [ESTABLISHED]
- **Department.** The corpus-level organizational unit — the numbered part folder (e.g., Part XXIX, "Corpus Architecture and Information Model") that owns the document. In this corpus each part corresponds to a major subdiscipline or infrastructure domain; the department field records that grouping explicitly rather than relying on file paths alone. [ESTABLISHED]
- **Subdiscipline.** A finer-grained classification within the department — e.g., within Bacteriology (Part III), a subdiscipline might be "Gram-positive pathogens" or "Extremophilic bacteria." Subdiscipline values are drawn from a per-part controlled vocabulary maintained alongside the part's chapters. [ESTABLISHED]
- **Subject tags.** A list of free-but-curated topical keywords describing the document's content (e.g., "CRISPR," "biofilms," "antibiotic resistance"). Tags are what make a document findable by topic independent of its taxonomy position; they are required to include both the entity names and the process names the chapter actually covers. Tags are normalized on write: singular/plural variants, capitalization, and hyphenation are canonicalized so that a query for "biofilm" retrieves chapters tagged "biofilms." [ESTABLISHED]

The choice of six identity-and-location fields rather than a single compound identifier reflects a deliberate redundancy: `domain_id` is compact and stable for machine use, `title` is for humans, `parent discipline`/`department`/`subdiscipline` provide three levels of taxonomic zoom for browsing, and `subject tags` provide the non-hierarchical, cross-cutting access path that pure taxonomy cannot supply. A reader who knows only "antibiotic resistance" — not which of Parts III, XXV, or XXVI owns it — can still reach the right chapters through tags. [ESTABLISHED]

## 3. Content Structure Fields

The next group describes what the document *is* and how it is organized.

- **Abstract.** A fixed-format summary of roughly 150–250 words stating the chapter's scope, central claims, and the evidence profile of its content. Abstracts carry inline evidence labels where claims of differing certainty appear, so that the summary itself is epistemically honest. [ESTABLISHED]
- **Detailed content.** The substantive body of the document — numbered sections of prose, figures, tables, and callouts. This field is not stored as metadata proper; rather, the schema requires that every content-bearing chapter declare which standard document type it instantiates (foundational treatise, advanced treatise, monograph-style deep dive, organism reference, molecular reference, methods reference, disease/application reference, case-study collection, frontiers/review chapter, or cross-disciplinary synthesis) and that its section structure conform to that type's template. [ESTABLISHED]
- **Definitions.** A glossary block of terms defined for the chapter's audience. Definitions are required for terms that are technical, contested in usage, or used differently across subdisciplines; each definition may carry an evidence label where the term's meaning itself is unsettled (as with "species" in prokaryotic taxonomy). [ESTABLISHED]
- **Key concepts.** A short list of the chapter's load-bearing ideas — the concepts a reader must grasp to use the chapter correctly. Key concepts are deliberately fewer than subject tags: typically five to twelve items naming ideas rather than topics. [ESTABLISHED]

## 4. Relational Fields

The relational fields turn the corpus from a document collection into a knowledge graph. Each field holds references — by identifier or canonical name — to entities registered elsewhere in the corpus.

- **Related organisms.** Taxa discussed substantively in the chapter: species, genera, or higher groups that are objects of study rather than passing mentions. Each entry links to the organism's reference entry (e.g., in Parts II–VIII) so that readers can traverse from a process chapter to the organisms that perform it. [ESTABLISHED]
- **Related genes and proteins.** Named gene products, protein families, and molecular machines treated in the chapter — e.g., *rpoB*, the 16S rRNA gene, RNA polymerase, restriction enzymes. These link to molecular reference entries and to genome annotations where available. [ESTABLISHED]
- **Related pathways.** Metabolic, regulatory, and informational pathways — glycolysis, the Entner–Doudoroff pathway, two-component signaling, competence development — linked to pathway-level reference entries in metabolism, genetics, and systems biology parts. [ESTABLISHED]
- **Related methods.** Experimental and computational methods the chapter relies on or teaches — PCR, fluorescence microscopy, metagenomic assembly, disk diffusion — linked to methods reference chapters in Parts XXXVI–XXXIX. [ESTABLISHED]
- **Related diseases or applications.** Clinical syndromes, epidemiological entities, or industrial/environmental applications connected to the chapter's content — e.g., tuberculosis, bioremediation of chlorinated solvents, starter-culture fermentation. [ESTABLISHED]
- **Related disciplines.** Adjacent fields whose concepts the chapter draws on or contributes to — biochemistry, immunology, ecology, engineering, information science. This field supports the cross-disciplinary synthesis chapters and lets readers outside microbiology enter the corpus at the right point. [ESTABLISHED]

Relational fields are populated selectively, not exhaustively: a chapter lists an organism only if the organism is treated as a subject (cultured, sequenced, pathologized, engineered), not merely mentioned in passing. This keeps the graph sparse enough to be meaningful — a dense "mentions" graph would reproduce the noise of full-text search with extra steps. Each relational entry may also carry a **role qualifier** (e.g., "model organism," "pathogen," "production host," "commensal") where the role is not obvious from the entity alone, because the same species can play radically different roles in different chapters — *Escherichia coli* is a model organism in Part XII, a pathogen in Part XXII, and a production chassis in Part XXXII. [ESTABLISHED]

All relational fields use **inverse-link maintenance**: when document A lists document B, the system records the reciprocal edge, so that graph traversals work in both directions and dangling references can be detected by audit. [ESTABLISHED]

## 5. Provenance and Evidence Fields

This group encodes the corpus's epistemic discipline — how we know what we claim.

- **References and source provenance.** A bibliography of the primary and secondary sources underlying the chapter's claims, with each reference carrying enough metadata (authors, year, venue, DOI/PMID where available) for independent verification. Where a chapter synthesizes without direct citation, the provenance note states that explicitly. Historical claims — e.g., the timeline of germ theory — must cite the standard historiography. [ESTABLISHED]
- **Evidence classification.** Every substantive claim in the corpus carries one of five labels, recorded inline and summarized at chapter level: **ESTABLISHED** (consensus, textbook-grade knowledge), **EMERGING** (active research area with growing but incomplete support), **HYPOTHESIS** (plausible, testable, not yet demonstrated), **CONTESTED** (active disagreement in the literature), and **HISTORICAL** (superseded or period-specific knowledge retained for context). The chapter-level metadata records the distribution of labels used, so a reader can gauge the chapter's overall certainty profile at a glance. [ESTABLISHED]
- **Confidence and uncertainty.** A structured note on what the chapter does *not* know: open questions, weak evidence, parameters with wide error bars, and topics where the literature is thin. Confidence is expressed qualitatively (high/moderate/low) per major claim cluster rather than as false-precision numbers. This field is mandatory for EMERGING, HYPOTHESIS, and CONTESTED material and is what distinguishes the corpus from a conventional textbook. [ESTABLISHED]
- **Date of creation.** The date the document was first written. [ESTABLISHED]
- **Date of last verification.** The date on which the chapter's factual content was last systematically checked against current literature. This is distinct from `last_updated` in the file header: the header records when the file was edited; verification records when its science was confirmed. A chapter can be edited (typo fix) without being re-verified, and a verified chapter can be stale if the field is old — both states are detectable. [ESTABLISHED]
- **Version.** A semantic-ish version number (major.minor) tracking content revisions. Major versions change scientific content; minor versions fix errors or formatting. Version history is retained so citations can pin to a specific edition of a chapter. [ESTABLISHED]
- **Author or responsible research agent.** The identity that produced the chapter — a human author, a research agent (e.g., `microbio-agent-146`), or a collaborative credit line. Agent-authored chapters carry the agent identifier so that automated generation is transparent and auditable. [ESTABLISHED]
- **Review status.** The workflow state of the document: DRAFT, IN REVIEW, REVIEWED, VERIFIED, or SUPERSEDED. Only VERIFIED chapters are treated as stable references for downstream synthesis; DRAFT and IN REVIEW material is usable but flagged. This field works with `status` in the file frontmatter, which tracks publication state separately from scientific review state. [ESTABLISHED]

Two fields deserve closer specification because they are easy to conflate. `version` is incremented on any content-affecting revision; `last_verified` changes only when a reviewer or agent has checked the chapter's claims against current sources and found them sound (or corrected them). A chapter at version 0.4 verified six months ago may be more trustworthy than a version 0.1 chapter verified last week — version measures change frequency, verification measures epistemic freshness, and both signals are needed because fast-moving fields (e.g., SARS-CoV-2 variants, antimicrobial breakpoints) can invalidate a chapter without anyone editing it. [ESTABLISHED] Similarly, `author_agent` distinguishes human-authored from agent-authored content; agent-authored chapters are held to the same evidence-labeling standard but are flagged in provenance so that downstream consumers can weight them appropriately while the corpus's agent-authorship practices mature. [EMERGING]

## 6. Document Types and Schema Interaction

The corpus defines ten standard document types, each a template that fixes section structure and partially constrains which metadata fields are mandatory:

1. **Foundational treatise** — the spine chapters teaching core concepts (e.g., microbial cell biology, genetics). Requires definitions, key concepts, and pedagogical ordering.
2. **Advanced treatise** — deeper, specialist-level chapters for graduate readers; requires confidence/uncertainty notes on contested material.
3. **Monographs** — exhaustive single-topic deep dives; require the fullest relational-field population.
4. **Organism reference** — profile-style entries keyed to taxa; require related genes, pathways, and methods fields to be densely populated.
5. **Molecular reference** — gene, protein, and pathway entries; require bidirectional organism and pathway links.
6. **Methods reference** — protocols and technique chapters; require related methods cross-links and explicit uncertainty about protocol variability.
7. **Disease/application reference** — clinical and industrial entries; require disease/application links and epidemiological provenance.
8. **Case studies** — narrative worked examples; require explicit statement of the evidence class of the case and its generalizability limits.
9. **Frontiers chapters** — horizon-scanning reviews of emerging areas; dominated by EMERGING and HYPOTHESIS labels with mandatory confidence notes.
10. **Cross-disciplinary synthesis** — chapters integrating microbiology with adjacent fields; require the related-disciplines field to be exhaustive.

A chapter declares its document type in its header metadata; the schema audit checks that type-appropriate fields are populated. This is how the "detailed content" bullet is operationalized: content structure is standardized per type, metadata structure is standardized corpus-wide. [ESTABLISHED]

The document-type layer also governs *length and granularity expectations*. Foundational treatises run long and pedagogical; organism reference entries are compact and encyclopedic; case-study chapters are narrative and bounded by the case; frontier chapters are explicitly provisional, with review dates expected to be short. Encoding these expectations in the type declaration — rather than in each chapter's prose — means that a reader can predict a chapter's shape from its type label, and an auditor can flag a "frontiers" chapter that has gone three years without verification. [ESTABLISHED] Interlinking between types is systematic: foundational treatises link down to reference entries for specifics; reference entries link up to treatises for context; methods chapters link sideways to every domain chapter that uses the technique; disease references link to both organism and methods chapters; synthesis chapters link across all of the above. The schema's relational fields are what make these traversals machine-checkable rather than merely conventional. [ESTABLISHED]

## 7. Population, Validation, and Evolution Rules

Schema fields are populated at authoring time by the writing agent and checked by automated validators. Rules: required fields may not be empty; controlled-vocabulary fields must resolve to registered terms; relational fields must resolve to existing entity identifiers or be marked `UNRESOLVED` (which itself flags a needed reference chapter); inline evidence labels must be drawn from the five-value vocabulary; and `last_verified` may not postdate `last_updated` without a corresponding content change. [ESTABLISHED]

Validation runs at three levels. **Field-level checks** verify syntax, vocabulary membership, and date coherence. **Chapter-level checks** verify completeness against the document type's mandatory-field list. **Corpus-level audits** periodically verify referential integrity — that every relational field resolves, every identifier is unique, every `supersedes` chain terminates, and every domain part's chapters agree on shared entity names. Audit results are themselves recorded as corpus metadata, so the health of the schema is measurable rather than assumed. [ESTABLISHED]

A worked example clarifies the intended end state. This chapter's own frontmatter declares `domain_id: MB-XXIX-146`, title, version 0.1, DRAFT status, agent authorship, keywords, and the full evidence-label vocabulary. Its body declares its document type (cross-disciplinary synthesis, since it integrates information science with microbiology corpus design), populates relational fields implicitly through citations to Parts II–XXXIX, and labels its claims inline. A downstream query — "show me all DRAFT chapters in Part XXIX whose last verification is older than one year" — is answerable purely from metadata, which is the standard the schema is designed to meet. [ESTABLISHED]

The schema itself is versioned. Changes are additive where possible; renaming or repurposing a field requires a migration note and re-validation of affected chapters. Because the corpus is large and agent-maintained, the schema's stability — not its completeness — is the primary quality criterion: a small set of well-enforced fields serves the corpus better than an ambitious set that drifts. [ESTABLISHED] New fields are introduced only when a demonstrated need (a recurring unanswerable query, a class of broken links) justifies the coordination cost.

## 8. Serialization and Storage Format

In practice the schema is serialized as a YAML frontmatter block delimited by `---` lines at the head of each Markdown file, followed by the document body. This choice has concrete consequences. YAML is both human-readable and trivially parseable, so agents, scripts, and static-site generators can extract metadata without a database; keeping metadata co-located with content means a chapter is a single portable file that survives being moved, copied, or served individually. The frontmatter carries the core scalar fields (`domain_id`, `title`, `version`, `status`, dates, `author_agent`, `keywords`, `evidence_labels`); the relational fields and richer structures (per-claim evidence, confidence notes, document-type declaration) live in the body where they can be expressed as prose and tables rather than forced into scalar syntax. A corpus-level index file (`00_MASTER_INDEX`) aggregates the frontmatter of all chapters into a single navigable map. [ESTABLISHED] This hybrid — machine-readable header, human-readable body, aggregated index — is deliberately modest: it imposes structure where automation needs it and leaves freedom where judgment is required. [ESTABLISHED]

## 9. Limitations and Open Questions

Several limitations deserve explicit acknowledgment. [CONTESTED] in the information-science literature is how much structure to impose: over-specified schemas ossify and resist new subdisciplines; under-specified schemas degrade into unqueryable prose. The current balance — fixed core fields plus curated tag vocabularies — is a judgment call, not a settled optimum. [CONTESTED] The evidence-label vocabulary, while useful, compresses a multidimensional epistemic space (replication status, effect size, consensus strength) into five values; finer gradations may be needed as the corpus matures. [EMERGING] Automated entity resolution for relational fields — matching "RNA polymerase" mentions to canonical molecular-reference IDs — remains imperfect, and `UNRESOLVED` markers are expected to persist in early corpus builds. [ESTABLISHED] Finally, multilingual or aliased entity names (e.g., gene renamings such as the *yfi*/*ompR* class of changes) require alias tables that the schema anticipates but that are still under construction. [HYPOTHESIS] that graph-structured metadata will measurably improve retrieval quality over plain full-text search is plausible but unproven at corpus scale; the schema is designed to test this hypothesis empirically. [HYPOTHESIS]

## 10. Summary

The standard metadata schema is the corpus's immune system for information quality: it makes every document findable, every claim traceable, every relationship traversable, and every unit of knowledge's certainty legible. Its twenty-four fields span identity, content structure, relational linkage, and epistemic provenance; its five evidence labels and mandatory confidence notes distinguish it from conventional reference works; and its interaction with the ten standard document types ensures that uniform metadata does not mean uniform content. As the corpus grows, the schema — stable in its core, extensible at its edges — is what will allow it to remain a coherent whole rather than a fragmented library. [ESTABLISHED]
