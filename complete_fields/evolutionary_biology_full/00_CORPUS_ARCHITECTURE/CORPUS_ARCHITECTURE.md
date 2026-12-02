---
domain_id: EV-00-002
title: Corpus Architecture — Design Rationale for the Evolutionary Biology Corpus
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-arch
keywords: [corpus design, information architecture, evolutionary biology, directory structure, documentation]
evidence_labels: [ESTABLISHED]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/00_CORPUS_ARCHITECTURE/CORPUS_ARCHITECTURE.md
document_type: document
last_reviewed: 2026-11-25
---

# Corpus Architecture — Design Rationale

## Abstract

This document explains the structural logic of the *Evolutionary Biology — Complete Corpus*. The discipline was partitioned into twenty-five parts according to a single organizing principle: evolutionary biology is simultaneously a set of **mechanisms** (how heritable change happens), a set of **histories** (what actually happened over deep time), and a set of **explanatory practices** (how scientists reconstruct and test those histories). The architecture therefore alternates between mechanistic parts (II–XIV) that explain how evolution works and historical/applied parts (IX–XVI) that document what evolution produced, while reserving dedicated parts for methods (XVII–XVIII), philosophy (XIX), frontiers (XX), reference works (XXI–XXII), and governance (XXIII–XXV). Every chapter is written to stand alone but cross-references sibling chapters so that the corpus functions as a network rather than a stack of monographs.

## Keywords

corpus design; information architecture; evolutionary biology; directory structure; documentation

## 1. Why This Structure?

### 1.1 The three-question problem

A student asking "what is evolution?" receives three different answers depending on context: (a) a mechanism answer — allele frequencies change because of selection, drift, mutation, migration; (b) a history answer — mammals diversified after the K–Pg extinction, birds are living dinosaurs; (c) an epistemology answer — we know this because phylogenetic methods applied to genomic and fossil data are statistically robust. A corpus that organizes purely by topic would force the reader to reconstruct this three-layered answer themselves. The 25-part structure instead makes the layers explicit: Parts I–VIII cover mechanisms and their immediate theoretical context; Parts IX–XIV cover the historical and organismal products of those mechanisms; Parts XV–XVI cover applied consequences; Parts XVII–XVIII cover the methods used to generate the evidence; Parts XIX–XX cover interpretive and frontier questions.

### 1.2 Ordering for progressive disclosure

The parts are ordered so that each builds on the previous without requiring forward references for basic comprehension. A reader who stops after Part VIII has a complete, self-consistent account of evolutionary mechanisms. Parts IX–XIV then supply the narrative content that makes those mechanisms consequential. The encyclopedias (XXII) deliberately come late because they assume familiarity with the main chapters — they are reference works, not introductions.

## 2. The 25-Part Structure

| Part | Roman | Scope | Approx. word share |
|------|-------|-------|---------------------|
| I | — | Foundations: orientation, history, terminology | ~2% |
| II | — | Genetic foundations: heredity, variation, inheritance | ~4% |
| III | — | Mechanisms: selection, drift, gene flow, sexual selection | ~5% |
| IV | — | Theory and models: synthesis, mathematics, game theory | ~4% |
| V | — | Speciation: concepts, mechanisms, isolation, hybridization | ~3% |
| VI | — | Macroevolution: radiations, trends, convergence, tempo | ~3% |
| VII | — | Evo-Devo: development, plasticity, morphology | ~3% |
| VIII | — | Molecular and genomic evolution | ~4% |
| IX | — | History of life: origin to vertebrates | ~4% |
| X | — | Paleontology: record, time, eras, extinctions | ~3% |
| XI | — | Ecology: adaptation, coevolution, geography | ~3% |
| XII | — | Behavior: sociality, signaling, cognition | ~3% |
| XIII | — | Human evolution: primates, hominins, culture | ~4% |
| XIV | — | Microbes, viruses, parasites | ~3% |
| XV | — | Applied: medicine, agriculture, conservation | ~4% |
| XVI | — | Artificial selection and domestication | ~2% |
| XVII | — | Methods: comparative, phylogenetic, molecular, fossil, experimental | ~4% |
| XVIII | — | Computational: simulation, bioinformatics, AI | ~3% |
| XIX | — | Philosophy: metaphysics, epistemology, controversies | ~3% |
| XX | — | Frontiers: evolvability, transitions, epigenetics, astrobiology | ~4% |
| XXI | — | Case studies and landmark discoveries | ~3% |
| XXII | — | Encyclopedias: nine volumes | ~6% |
| XXIII | — | Integration: knowledge graph | ~2% |
| XXIV | — | Governance: evidence, sources, QA, architecture | ~2% |
| XXV | — | Glossary | ~1% |

The percentages are design targets, not quotas; the First Edition's ~500,000-word budget is distributed so that mechanism and history parts receive slightly more weight than reference parts.

## 3. Directory Naming Convention

### 3.1 The `NN_UPPER_SNAKE` pattern

Every content directory is named `<part-number>_<PART_NAME_IN_UPPER_SNAKE>`, zero-padded to two digits. The numbering is contiguous from `02` (Part I, Foundations) through `25` (Glossary). `00_CORPUS_ARCHITECTURE/` is reserved for meta-documents — the files you are reading — and does not correspond to a numbered part.

**Why skip `01`?** The numbering anticipates a possible `01_ORIENTATION/` or `01_READ_ME/` directory for corpus-level introductory material (e.g., a "How to Use This Corpus" guide) that may be added in a future edition. Reserving `01` keeps the architecture extensible without renumbering everything.

### 3.2 Shared directories

Parts XXIII and XXIV both live under `24_INTEGRATION_GOVERNANCE_AND_QUALITY/` because they form a single operational unit: the knowledge graph (XXIII) is meaningless without the governance rules (XXIV) that define its semantics, and the governance chapters reference the graph's structure. Chapter files within the directory use the chapter number as a prefix (e.g., `CH100_INTEGRATED_KNOWLEDGE_GRAPH.md`), so the logical separation is preserved at the file level even though the directory is shared.

### 3.3 File naming

Within each directory, files are named `CH<NNN>_<SHORT_TITLE>.md` for chapters and `GLOSSARY.md` (or similar) for the glossary. The `CH` prefix ensures alphabetical sorting matches chapter order. Encyclopedia volumes use `ENC<NN>_<TOPIC>.md` (e.g., `ENC91_CONCEPTS.md`) to distinguish them from main chapters at a glance.

## 4. File Conventions

### 4.1 YAML frontmatter

Every `.md` file begins with a YAML frontmatter block (see `METADATA_SCHEMA.md` for the complete specification). The minimal required fields are `domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `keywords`, and `evidence_labels`. The `domain_id` encodes the part and chapter (e.g., `EV-09-033` for Chapter 33, Molecular Evolution, in Part VIII).

### 4.2 Internal structure

Every chapter file follows this skeleton:

```
---
[frontmatter]
---

# <Chapter Title>

## Abstract
[150–250 words]

## Keywords
[one line]

## 1. <Section>
### 1.1 <Subsection>
...
```

Numbered sections (`## 1.`, `## 2.`, ...) provide stable anchors for cross-referencing. Subsections use `###` headings. Deeper nesting is permitted but discouraged unless the chapter's complexity demands it.

### 4.3 Length targets

Main chapters target 4,000–5,500 words. Encyclopedia entries are shorter (500–1,500 words per entry, with each encyclopedia chapter containing 20–50 entries). Case studies target 5,000–8,000 words. Governance chapters are 3,000–5,000 words. The ~500,000-word corpus total is the binding constraint.

### 4.4 Evidence labeling

Every substantive claim carries an evidence label from the ten-category system (see `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md`). Labels appear inline as bracketed tags (e.g., `[ESTABLISHED]`, `[CONTESTED]`) or in dedicated "Evidence" subsections. The corpus does not use a single "confidence" score; instead, the category system preserves the *kind* of support, which is more informative.

## 5. Cross-Referencing Strategy

### 5.1 The problem

A 500,000-word corpus with 104 chapters will generate thousands of cross-references. Unstructured "see Chapter X" references rot quickly: chapter numbers change, titles are ambiguous, and readers cannot follow links across the file system without a consistent convention.

### 5.2 The solution: stable identifiers + semantic links

Every chapter has a `domain_id` (e.g., `EV-09-033`) that is stable across editions. Cross-references use the format:

```
See Chapter 33 (Molecular Evolution; EV-09-033) for details on molecular clocks.
```

This gives readers both the human-readable chapter number/title and the machine-readable identifier. The knowledge graph (Chapter 100) formalizes these links as edges, enabling automated traversal and consistency checking.

### 5.3 Reference types

| Type | Format | Example |
|------|--------|---------|
| Chapter reference | `Chapter N (Title; EV-XX-NNN)` | `Chapter 15 (Modern Evolutionary Synthesis; EV-05-015)` |
| Encyclopedia entry | `Encyclopedia: <Volume> — <Entry>` | `Encyclopedia: Mechanisms — Natural Selection` |
| Glossary term | `Glossary: <term>` | `Glossary: fitness` |
| Internal section | `Section N.M` | `Section 3.2 of this chapter` |

### 5.4 Bidirectional linking

Major cross-references are bidirectional: if Chapter 9 (Natural Selection) references Chapter 22 (Reproductive Isolation), Chapter 22 should reference back to Chapter 9 where relevant. This is enforced during quality assurance (Chapter 103), not automatically, because not every reference warrants a backlink.

## 6. How Encyclopedias Relate to Main Chapters

### 6.1 Complementary, not duplicative

The nine encyclopedia volumes (Chapters 91–99) do not repeat the main chapters. Instead, they provide **concise, entry-level access** to the same material. A reader who wants a two-paragraph definition of "effective population size" consults `ENC91_CONCEPTS` or `ENC94_GENES_AND_GENOMES`; a reader who wants a ten-page treatment with derivations and case studies reads Chapter 7 (Population Genetics; EV-03-007).

### 6.2 Editorial division of labor

- **Main chapters** develop arguments, present evidence, and discuss controversies at length.
- **Encyclopedia entries** state the consensus position, list key references, and flag contested aspects briefly.
- **Glossary** provides bare definitions with pointers to both.

This three-tier system (chapter → encyclopedia → glossary) serves readers at different depths without duplicating content.

### 6.3 Synchronization

When a main chapter is updated, the corresponding encyclopedia entries and glossary terms are reviewed for consistency. This is tracked in the knowledge graph: each encyclopedia entry declares which main chapter(s) it summarizes, and the QA process (Chapter 103) checks that the summary accurately reflects the chapter's current state.

## 7. Extensibility for Later Editions

### 7.1 Adding new chapters

New chapters are assigned the next available number within their part (e.g., a new chapter on "Ancient DNA" might be Chapter 76a or inserted as Chapter 76.5, though integer renumbering is preferred for stability). The `domain_id` is assigned at creation and never changes.

### 7.2 Adding new parts

A 26th part would receive directory `26_<NAME>`. The master index (this file's sibling, `MASTER_INDEX.md`) is updated to reflect the new structure. The knowledge graph schema is versioned independently so that new node/edge types can be added without breaking existing content.

### 7.3 Versioning

File-level `version` fields track minor updates (typo fixes, clarifications). Corpus-level version is tracked in a `CORPUS_VERSION.md` file at the root (to be created in a future edition). Major structural changes (new parts, reorganized chapters) trigger a minor version bump of affected files and a note in the changelog.

## 8. Design Principles Summary

1. **Mechanism–history–epistemology triad**: every topic is presented at all three levels where applicable.
2. **Progressive disclosure**: foundations before applications, consensus before controversy.
3. **Stable identifiers**: `domain_id` and chapter numbers are permanent; titles may be refined.
4. **Evidence transparency**: claims are labeled by *kind* of support, not just confidence.
5. **Reference layering**: chapters for depth, encyclopedias for breadth, glossary for lookup.
6. **Machine-readable backbone**: the knowledge graph makes the corpus navigable by software, not just humans.
7. **Extensibility**: the architecture accommodates growth without breaking existing content.

## 9. The Knowledge Graph as Architectural Keystone

### 9.1 From documents to knowledge

The corpus's most distinctive architectural feature is the Integrated Evolutionary Knowledge Graph (Chapter 100). While traditional reference works are collections of documents, the knowledge graph transforms the corpus into a network of interconnected claims. This has several implications:

- **Cross-references become edges:** Every "see Chapter X" reference is formalized as a typed edge in the graph, enabling automated traversal and consistency checking.
- **Claims become nodes:** Individual claims (e.g., "natural selection increases mean fitness") are represented as nodes with evidence labels, allowing the graph to track epistemic status at a granular level.
- **Queries become possible:** Researchers can ask questions like "What are all the mechanisms that contribute to speciation?" and receive answers synthesized from across the corpus, not just from a single chapter.

### 9.2 Graph-chapter correspondence

The knowledge graph is not a separate document; it is a formalization of relationships already implicit in the chapters. Each chapter contributes nodes and edges to the graph as it is written. The graph specification (`KNOWLEDGE_GRAPH_SPECIFICATION.md`) defines the schema, node types, edge types, and provenance requirements.

### 9.3 Implementation strategy

For the First Edition, the knowledge graph will be maintained as a structured JSON file (or set of files) that can be parsed by custom tooling. Each node and edge references the `domain_id` of the chapter(s) where it is discussed, ensuring that the graph remains grounded in the corpus's textual content. Automated tools will periodically validate the graph against the chapter files, flagging inconsistencies (e.g., a claim labeled `[ESTABLISHED]` in one chapter but `[HYPOTHESIS]` in another).

## 10. Quality Assurance Architecture

### 10.1 Multi-layered review

The corpus employs a multi-layered quality assurance process:

1. **Author self-review:** Authors check their work against the evidence-labeling rules and metadata schema.
2. **Peer review:** Chapters are reviewed by domain experts before publication.
3. **Automated consistency checking:** Tools validate frontmatter, cross-references, and evidence labels.
4. **Periodic audit:** High-traffic chapters are re-audited annually for currency and accuracy.

### 10.2 Errata management

Errors are tracked in a centralized errata file (to be created in a future edition). Each erratum records the chapter, the error, the correction, and the date of the fix. Errata are also propagated to the knowledge graph, ensuring that downstream consumers (e.g., encyclopedia entries that summarize the chapter) are updated accordingly.

### 10.3 Version control

All files are versioned using semantic versioning (see `METADATA_SCHEMA.md`). The corpus-level version is tracked in `CORPUS_VERSION.md`. Changes are documented in a changelog, and significant revisions trigger notifications to stakeholders (e.g., contributors, reviewers, downstream users).

## 11. Interoperability and Export

### 11.1 Export formats

The corpus is designed to be exportable to multiple formats:

- **Markdown:** The native format, suitable for version control and human reading.
- **HTML:** For web publication, with cross-references resolved as hyperlinks.
- **PDF:** For print publication, with a generated table of contents and index.
- **JSON-LD:** For semantic web integration, with the knowledge graph serialized as linked data.
- **EPUB:** For e-book distribution.

### 11.2 API access

Future editions may provide an API for programmatic access to the corpus. The API would expose endpoints for:

- Searching chapters by keyword or `domain_id`.
- Traversing the knowledge graph.
- Retrieving glossary definitions.
- Submitting errata or feedback.

The API design will be specified in a future architecture document.

## 12. Content Authoring Guidelines

### 12.1 Writing style

All chapters are written in rigorous scientific prose. The target audience is readers with some scientific background — undergraduates in biology, graduate students, and researchers — but technical terms are defined on first use. Mathematical derivations are included where they illuminate the biology but are not required for comprehension.

**Style rules:**

- Use active voice where possible.
- Prefer concrete examples over abstract generalizations.
- Define technical terms on first use.
- Cite primary literature where available; do not fabricate citations.
- Present contested topics fairly, with both sides represented.
- Use American English spelling and conventions.

### 12.2 Section structure

Every chapter follows the skeleton specified in Section 4.2. Within that skeleton, authors have latitude to organize content as needed, but the following patterns are recommended:

- **Historical chapters:** Chronological organization, with key figures and discoveries highlighted.
- **Mechanism chapters:** Mechanism → evidence → exceptions → current understanding.
- **Method chapters:** Principle → procedure → applications → limitations.
- **Case-study chapters:** Background → methods → results → interpretation → broader significance.

### 12.3 Length management

The ~500,000-word corpus budget requires discipline. Authors should aim for the target length (4,000–5,500 words for main chapters) and resist the temptation to include everything known about a topic. The encyclopedias and glossary provide space for comprehensive coverage; chapters should focus on coherent argument and evidence.

### 12.4 Citation practices

The corpus does not use formal bibliographic citations in the traditional sense (author-year, footnotes). Instead, claims are attributed to "the scientific literature" or to specific studies by name where helpful (e.g., "Lenski's long-term evolution experiment"). This keeps the text readable while maintaining traceability. For readers who need formal citations, the knowledge graph links to the primary literature where available.

## 13. Technology Stack

### 13.1 Authoring tools

- **Text editor:** Any text editor that supports Markdown (e.g., VS Code, Sublime Text, Vim).
- **Version control:** Git for tracking changes and collaborating.
- **Frontmatter validation:** Custom scripts or YAML linters.
- **Link checking:** Automated tools to verify cross-references.

### 13.2 Rendering and publishing

- **Static site generation:** Markdown files can be rendered to HTML using tools like Jekyll, Hugo, or MkDocs.
- **PDF generation:** Pandoc or similar tools can convert Markdown to PDF.
- **E-book generation:** Pandoc or Calibre can convert Markdown to EPUB.

### 13.3 Knowledge graph tools

- **Graph database:** Neo4j or Amazon Neptune for efficient traversal.
- **Visualization:** Tools like Gephi, Cytoscape, or custom D3.js visualizations.
- **Query interface:** SPARQL for RDF/OWL, Cypher for Neo4j, or custom APIs for JSON.

## 14. Governance and Decision-Making

### 14.1 Decision-making authority

Architectural decisions (e.g., adding a new part, changing the directory structure) require consensus among the core team. Editorial decisions (e.g., accepting a chapter for publication, resolving a factual dispute) are made by the relevant domain expert. Technical decisions (e.g., choosing a validation tool) are delegated to the technical team.

### 14.2 Conflict resolution

When disagreements arise, the following process is used:

1. **Identify the disagreement:** Is it factual, interpretive, or stylistic?
2. **Gather evidence:** What does the scientific literature say?
3. **Consult experts:** If the disagreement is technical, consult domain experts.
4. **Document the decision:** Record the decision and rationale in the relevant chapter or architecture document.
5. **Communicate:** Notify affected stakeholders of the decision.

### 14.3 Transparency

All architectural decisions are documented in the architecture files. Significant changes are announced in the changelog. The corpus is designed to be transparent about its own structure and standards.

## 16. Relationship to Other Architecture Documents

### 16.1 MASTER_INDEX.md

The master index provides the complete table of contents and directory-to-part mapping. This document provides the design rationale; the master index provides the navigational structure. They are complementary: the index tells readers *where* things are, while this document explains *why* they are organized that way.

### 16.2 EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md

The evidence system defines the ten-category classification for labeling claims. This document specifies *how* the labels are used in the corpus's structure (frontmatter, inline tags, knowledge graph edges). The evidence system defines the *what*; this document defines the *how*.

### 16.3 METADATA_SCHEMA.md

The metadata schema defines the YAML frontmatter fields. This document explains *why* those fields exist and how they support the corpus's goals. The schema defines the *what*; this document provides the *context*.

### 16.4 KNOWLEDGE_GRAPH_SPECIFICATION.md

The knowledge graph specification defines the schema for Chapter 100. This document explains *why* the knowledge graph is architecturally central and *how* it integrates with the rest of the corpus. The specification defines the *what*; this document provides the *rationale*.

### 16.5 Chapter 104 (Knowledge Architecture and Organization)

Chapter 104 is the main-chapter counterpart to this document. While this document is written for architects and contributors, Chapter 104 is written for readers who want to understand how the corpus is organized. The two documents should be consistent; Chapter 104 may summarize this document rather than repeat it.

## 18. A Worked Example: Tracing a Topic Through the Corpus

To illustrate how the architecture works in practice, consider the topic of **antibiotic resistance**.

### 18.1 Entry points

A reader interested in antibiotic resistance has multiple entry points:

- **Chapter 63 (Microbial Evolution; EV-15-063):** Discusses how bacteria evolve resistance mechanisms.
- **Chapter 67 (Evolution of Antimicrobial Resistance; EV-16-067):** Focuses specifically on resistance evolution and management.
- **Chapter 66 (Evolutionary Medicine; EV-16-066):** Discusses the clinical implications.
- **Encyclopedia: Mechanisms — Mutation:** Provides a concise definition of mutation as the source of resistance variation.
- **Encyclopedia: Evidence — Experimental Evolution:** Points to experimental demonstrations of resistance evolution.

### 18.2 Knowledge graph traversal

In the knowledge graph, the reader can start at the node `concept:antibiotic-resistance` and traverse edges to related nodes:

- `mechanism:mutation` → `concept:antibiotic-resistance` [causes, ESTABLISHED]
- `concept:antibiotic-resistance` → `concept:fitness` [increases_under_selection, ESTABLISHED]
- `study:lenski-ltee` → `concept:antibiotic-resistance` [demonstrates, ESTABLISHED]
- `concept:antibiotic-resistance` → `concept:evolutionary-medicine` [applications, EMERGING]

### 18.3 Cross-references

The chapter on antibiotic resistance cross-references:

- Chapter 5 (Genetic Variation and Mutation) for the source of resistance variation.
- Chapter 9 (Natural Selection) for the selection pressure.
- Chapter 66 (Evolutionary Medicine) for clinical applications.
- Chapter 76 (Experimental Evolution) for laboratory demonstrations.
- Chapter 89 (Landmark Case Studies) for the canonical examples.

This multi-layered approach ensures that readers can access antibiotic resistance at the appropriate level of depth, whether they are undergraduates encountering the concept for the first time or researchers seeking the latest developments.

## 20. Comparison with Existing Reference Works

### 20.1 Advantages over traditional textbooks

Traditional evolutionary biology textbooks (e.g., Futuyma's *Evolution*, Ridley's *Evolution*) are linear, single-author works. They are excellent for sequential learning but less suited for reference or for tracking the latest developments. The corpus offers several advantages:

- **Modularity:** Each chapter stands alone, allowing readers to access specific topics without reading the entire work.
- **Currency:** The corpus can be updated continuously, whereas textbooks are revised on multi-year cycles.
- **Breadth:** The corpus covers more subfields than any single textbook, including applied topics (medicine, agriculture) and frontiers (astrobiology, artificial life).
- **Machine-readability:** The knowledge graph and metadata schema enable automated querying and integration with other resources.

### 20.2 Advantages over review articles and journals

Review articles and journals provide cutting-edge research but are fragmented across publications and often assume specialized knowledge. The corpus offers:

- **Synthesis:** Each chapter synthesizes the current state of knowledge in its domain.
- **Context:** Chapters provide historical and conceptual context that journal articles typically omit.
- **Accessibility:** The corpus is written for a broader audience than specialist journals.
- **Stability:** Unlike journal articles, which may be superseded by new findings, chapters are periodically updated to reflect the current consensus.

### 20.3 Limitations

The corpus has limitations compared to other resources:

- **Depth:** Individual chapters cannot match the depth of a dedicated monograph or a series of review articles.
- **Currency:** While the corpus is updated more frequently than textbooks, it cannot match the immediacy of preprints or conference proceedings.
- **Authority:** As a multi-author work, the corpus lacks the unified voice of a single-author textbook. Quality depends on the consistency of editorial standards.
- **Completeness:** No reference work can cover everything; the corpus makes choices about what to include and what to exclude.

## 22. Final Notes

### 22.1 The architecture as a living document

The corpus architecture is not a static specification; it is a living document that evolves alongside the corpus. As new parts are added, new technologies are adopted, and new editorial practices emerge, this document will be updated to reflect the current state of the architecture. The version history of this document is tracked in its frontmatter, and significant changes are documented in the changelog.

### 22.2 The architecture as a model for other corpora

The design principles outlined in this document — mechanism–history–epistemology triad, progressive disclosure, stable identifiers, evidence transparency, reference layering, machine-readable backbone, and extensibility — are not specific to evolutionary biology. They could be applied to other scientific disciplines (e.g., climate science, neuroscience, materials science) to create similarly structured corpora. The architecture documents in this directory may serve as templates for such efforts.

### 22.3 The architecture as a promise

Ultimately, the corpus architecture is a promise to readers: that the corpus will be organized logically, written rigorously, labeled transparently, and maintained responsibly. The architecture documents are the contract that makes this promise credible. As long as the corpus adheres to these standards, readers can trust that what they find is accurate, well-organized, and up-to-date.

## 23. Conclusion

The corpus architecture is designed to balance completeness, rigor, and usability. The 25-part structure organizes evolutionary biology into coherent, progressive units. The directory and file conventions ensure consistency and machine-readability. The cross-referencing strategy makes the corpus navigable as a network rather than a stack of monographs. The knowledge graph provides the semantic backbone that ties everything together. And the quality assurance architecture ensures that the corpus maintains scientific rigor as it grows.

The architecture is not static; it will evolve as the corpus grows and as new technologies become available. But the core principles — mechanism–history–epistemology triad, progressive disclosure, stable identifiers, evidence transparency, reference layering, machine-readable backbone, and extensibility — will remain constant.

