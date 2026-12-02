---
domain_id: AIIS-29-149
title: "Information Science Terminology — Library, Archives, Metadata, and Knowledge Organization"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-final-gapfill
keywords: [information science terminology, knowledge organization, classification, metadata, cataloging, archives, digital libraries, controlled vocabularies, bibliometrics]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/29_GLOSSARIES_DICTIONARIES/CH149_INFORMATION_SCIENCE_TERMINOLOGY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Information Science Terminology — Library, Archives, Metadata, and Knowledge Organization

## Abstract

This glossary defines the professional vocabulary of information science and its allied disciplines: knowledge organization systems (classification schemes, thesauri, ontologies), descriptive and technical metadata, cataloging and bibliographic control, authority control, identifiers and persistent naming, archives and records management, digital libraries and repositories, preservation, information retrieval vocabularies, bibliometrics, and knowledge management. Entries give the term, a precise definition, the division(s) where the concept is developed, and usage notes where meaning is contested or context-dependent. The chapter assumes the Master Glossary (Chapter 144) for general terms and the Technical Terminology chapter (Chapter 145) for computational terms; it is intended for readers bridging AI systems and traditional information institutions.

## Keywords

information science terminology, knowledge organization systems, classification, metadata standards, cataloging, archives, records management, digital libraries, controlled vocabularies, bibliometrics

## 1. Knowledge Organization Systems (KOS)

**Knowledge organization system (KOS)** — Any system for representing and organizing knowledge: classification schemes, thesauri, taxonomies, ontologies, authority files, metadata schemas; the umbrella term for Division 15 (Chapter 71) (Division 15).

**Ontology** — A formal specification of a conceptualization: classes, properties, relations, and constraints for a domain; enables reasoning and interoperability (Divisions 09/15).

**Taxonomy** — A hierarchical classification of terms into parent–child categories; typically shallower and less formal than an ontology (Divisions 15/24).

**Thesaurus** — A controlled vocabulary with hierarchical (BT/NT), associative (RT), and equivalence (USE/UF) relationships; standard in libraries and indexing (Divisions 15/16).

**Classification scheme** — An enumerative or analytico-synthetic system assigning notations to subjects; examples: DDC, LCC, UDC (Divisions 15/71).

**Faceted classification** — A classification built by combining orthogonal facets (e.g., Ranganathan's PMEST: Personality, Matter, Energy, Space, Time); colon classification and modern faceted navigation derive from this (Division 15).

**Enumerative classification** — A scheme listing all subject classes explicitly (DDC, LCC); vs. analytico-synthetic schemes that synthesize subjects from components (UDC, colon) (Division 15).

**Subject heading** — A controlled term (or string of terms) assigned to a resource to indicate its subject; LCSH is the dominant scheme (Divisions 15/74).

**Authority file / authority control** — A controlled list of authorized forms of names and subjects, linking variants (see §3) (Divisions 15/72).

**Concept scheme** — A KOS organizing concepts rather than terms; SKOS (Simple Knowledge Organization System) is the W3C standard for publishing them as linked data (Division 15).

**Semantic web / linked data** — The W3C vision of a web of machine-readable linked data using RDF, RDFS, OWL, and SPARQL; KOSs are published as linked data via SKOS (Divisions 09/15).

**SKOS** — Simple Knowledge Organization System; RDF vocabulary for concept schemes, supporting broader/narrower/related relationships and alternate labels (Division 15).

**OWL** — Web Ontology Language; W3C standard for ontologies enabling formal semantics, reasoning, and inference (Divisions 09/15).

**RDF** — Resource Description Framework; W3C standard for representing resources as subject–predicate–object triples (Divisions 09/15/17).

**RDFS** — RDF Schema; lightweight vocabulary for defining classes and properties with subClassOf, subPropertyOf, domain, range (Division 15).

**SPARQL** — Query language for RDF/linked data; analogous to SQL for knowledge graphs (Divisions 09/15).

## 2. Classification Systems in Practice

**DDC (Dewey Decimal Classification)** — Enumerative decimal classification (Melvil Dewey, 1876); ~200k+ notation classes; dominant in public and school libraries; OCLC maintains it (Division 15).

**UDC (Universal Decimal Classification)** — Analytico-synthetic extension of DDC with auxiliaries and faceted synthesis; dominant in European special libraries (Division 15).

**LCC (Library of Congress Classification)** — Enumerative scheme used by the Library of Congress and most US academic libraries; class letters + numbers (Division 15).

**LC Subject Headings (LCSH)** — The dominant subject-heading system worldwide; highly enumerative and specific; maintained by the Library of Congress (Divisions 15/72).

** Sears List** — A smaller, simpler subject-heading list for small libraries (Division 15).

**MeSH (Medical Subject Headings)** — Controlled vocabulary for biomedical indexing; maintained by NLM; basis of MEDLINE/PubMed indexing (Divisions 15/23).

**AGROVOC / CAB Thesaurus** — Domain thesauri for agriculture and applied life sciences (Division 15).

**GND (Gemeinsame Normdatei)** — German integrated authority file for persons, organizations, subjects; part of VIAF-linked authority control (Division 15).

**FAST (Faceted Application of Subject Terminology)** — A faceted derivative of LCSH enabling simpler, more scalable subject access (Division 15).

**BC2 / Basic Concepts** — Brian Slavic's theoretically grounded classification project revising LCC; debated in classification scholarship (Division 15) [CONTESTED as successor].

**Colon classification** — S.R. Ranganathan's analytico-synthetic scheme using PMEST facets; historically influential but not widely adopted (Division 15).

**BIBFRAME** — The Library of Congress's linked-data bibliographic model, successor to MARC-centric models (Divisions 15/74).

**FRBR / FRBRoo** — Functional Requirements for Bibliographic Records; entity model distinguishing Work, Expression, Manifestation, Item; basis of RDA (Divisions 15/74).

**RDA** — Resource Description and Access; the current cataloging content standard, successor to AACR2, aligned with FRBR/LRM (Divisions 15/74).

## 3. Controlled Vocabularies and Authority Control

**Controlled vocabulary (CV)** — A restricted set of preferred terms for indexing and retrieval, with defined relationships and cross-references (Divisions 15/72).

**Preferred term / authorized heading** — The single approved form of a term; all variants point to it via UF (use-for) references (Division 15/72).

**USE / UF references** — Thesaurus relationships: USE directs from a non-preferred term to the preferred one; UF marks the reverse (Division 15).

**BT / NT / RT** — Broader term / narrower term / related term; the standard hierarchical and associative relationship set in thesauri (Division 15).

**Synonym ring** — A set of terms considered equivalent for indexing; implemented via USE/UF in controlled vocabularies (Division 15).

**Authority control** — Maintaining consistent authorized forms of names (persons, organizations, places, works) across a catalog so all items by/about an entity are collocated (Divisions 15/72/74).

**Name authority file** — A controlled list of authorized name forms with variant names and identifying attributes; e.g., LCNAF, VIAF (Divisions 15/74).

**VIAF** — Virtual International Authority File; aggregates national authority files (LCNAF, GND, BnF, etc.) into a single virtual file (Division 15).

**ORCID / ISNI / ROR / GRID** — Identifier systems for researchers (ORCID), persons/organizations generally (ISNI), and research organizations (ROR, GRID); enable disambiguation in scholarly infrastructure (Divisions 15/89).

**Homonym / polysemy** — In authority control: homonyms are distinct entities with the same name (require disambiguation); polysemy is multiple meanings of one form (Divisions 15/72).

**Cross-reference** — A see-reference directing users from a variant or related term to a preferred or related authorized term (Division 15).

**Posting / index term** — A controlled term actually assigned to a resource during indexing; determines retrieval recall (Divisions 15/16).

## 4. Metadata and Cataloging Standards

**Metadata** — Data about data/resources; divided into descriptive (what it is), structural (how it's organized), administrative (lifecycle/rights), and technical (file format) categories (Divisions 15/73).

**Dublin Core (DCMI)** — A simple 15-element metadata standard (title, creator, subject, description, etc.) widely used for web and repository metadata (Division 15).

**MARC (Machine-Readable Cataloging)** — The dominant library cataloging format since the 1960s; MARC21 is the current version used by most national libraries (Divisions 15/74).

**MARCXML / MODS / METS** — XML-based derivatives of MARC and related standards for exchange and encoding (Divisions 15/74).

**MODS** — Metadata Object Description Schema; richer than Dublin Core, simpler than full MARC; used by libraries for digital collections (Division 15).

**PREMIS** — Preservation Metadata Implementation Strategies; the standard for long-term preservation metadata (fixity, provenance, rights) (Divisions 15/89).

**VRA Core** — Metadata standard for visual resources (artworks, images, cultural heritage) (Division 15).

**EAD/EAC** — Encoded Archival Description / Encoded Archival Context; XML standards for archival finding aids and authority records (Divisions 15/89).

**Schema.org** — A vocabulary for structured data on the web (JSON-LD markup); used by Google/Bing for rich results and by schema.org community for web semantics (Divisions 15/75).

**IIIF (International Image Interoperability Framework)** — APIs for delivering and annotating images at scale, enabling interoperability across cultural heritage institutions (Divisions 15/88).

**METs / ALTO / hOCR** — METS packages structural metadata for digital objects; ALTO and hOCR encode OCR text and layout (Divisions 15/88).

**DACS / RAD / AACR2** — Descriptive content standards for archives (DACS), archival description (RAD), and older cataloging (AACR2, superseded by RDA) (Divisions 15/89).

**ISAD(G) / ISAAR(CPF)** — International standards for archival description and authority records (Divisions 15/89).

## 5. Cataloging, Description, and Bibliographic Control

**Cataloging** — The process of creating bibliographic records describing resources (title, author, publisher, subject, physical description) (Divisions 15/74).

**Bibliographic record / catalog record** — A structured description of a resource in a catalog; includes access points (author, subject, title) enabling retrieval (Divisions 15/74).

**Access point** — An indexable element of a catalog record (name, subject, title) through which users can find resources (Division 15/74).

**Main entry / added entry** — In cataloging: the primary access point (usually author or title) vs. secondary entries (added entries for subjects, series, etc.) (Division 74).

**Uniform title** — A standardized title form used to collocate different manifestations of a work (e.g., all editions of Shakespeare's Hamlet) (Division 74).

**Corporate body / conference / geographic name** — Types of authorized headings for non-person entities in catalogs (Division 72/74).

**Descriptive vs. subject cataloging** — Descriptive cataloging records what the resource *is* (title, author, publisher); subject cataloging assigns what it's *about* (subject headings) (Division 74).

**Catalog maintenance / retrospective conversion** — Ongoing updating of catalogs and conversion of legacy records (e.g., AACR2→RDA, MARC→BIBFRAME) (Divisions 15/74).

**Shared cataloging / copy cataloging** — Reusing existing catalog records rather than creating them; the economic basis of large catalogs like OCLC WorldCat (Division 74).

**WorldCat** — OCLC's global union catalog containing ~500 million records contributed by ~10,000 libraries (Division 74).

**Union catalog** — A catalog combining records from multiple libraries; WorldCat is the largest example (Divisions 15/74).

**Discovery layer / Primo / Summon** — Modern library discovery interfaces providing Google-like search across catalogs and databases, replacing legacy OPACs (Divisions 15/16/88).

**OPAC (Online Public Access Catalog)** — The traditional library catalog interface; largely superseded by discovery layers but still used in many institutions (Division 15).

## 6. Digital Libraries, Repositories, and Archives

**Digital library (DL)** — An organized collection of digital objects with associated services (search, access, preservation); broader than a digital repository (Division 18).

**Institutional repository** — A digital archive collecting an institution's scholarly output (preprints, postprints, theses, datasets); e.g., DSpace, EPrints (Divisions 18/88).

**Subject repository** — A repository for a discipline's output; arXiv (physics/math/CS), bioRxiv/medRxiv (biology/medicine), SSRN (social sciences) (Divisions 18/88).

**Open access (OA)** — Free, immediate access to research output; OA types: gold (journal), green (self-archived), diamond (no fees), bronze (free but not licensed) (Divisions 18/22).

**Preprint server** — A repository for manuscripts before peer review; accelerates dissemination but content unvetted (Divisions 18/88).

**DOAJ / DOAB / CORE** — Directory of Open Access Journals; Directory of Open Access Books; aggregator of repository content (Divisions 18/88).

**Data repository** — A specialized repository for research datasets; e.g., Zenodo, Dryad, Figshare, institutional data repositories (Divisions 18/88).

**Trusted Digital Repository (TDR)** — A repository meeting standards for long-term preservation (ISO 16363 audit; nestor seal; CoreTrustSeal) (Divisions 18/89).

**Digital preservation** — The active management of digital objects to ensure continued accessibility: bit preservation, format migration, emulation, metadata, fixity checking (Divisions 18/89).

**OAIS (Open Archival Information System)** — ISO 14721 reference model for archival systems; defines concepts like SIP, AIP, DIP, preservation metadata (Divisions 18/89).

**SIP / AIP / DIP** — Submission, Archival, and Dissemination Information Packages in the OAIS model (Division 89).

**Fixity** — The property of a digital object remaining unchanged; verified via checksums (MD5, SHA-256); central to preservation integrity (Divisions 18/89).

**Format obsolescence** — The risk that software/hardware needed to render a format disappears; preservation strategies include migration and emulation (Divisions 18/89).

**Emulation / migration** — Preservation strategies: emulation recreates the original software environment; migration converts content to current formats (Divisions 18/89).

**Bitstream / bit preservation** — Preserving exact binary content; necessary but insufficient — future users also need renderable, understandable content (Division 89).

## 7. Archives and Records Management

**Archives** — Records of enduring value preserved for their information content or evidentiary function; distinct from libraries (published materials) and records centers (active records) (Divisions 15/89).

**Records management** — The systematic control of records throughout their lifecycle: creation, classification, storage, retrieval, retention, disposition (Divisions 15/89).

**Records lifecycle** — The stages records pass through: creation → classification → storage → use → retention → disposition (archive or destroy) (Division 89).

**Retention schedule** — A documented policy specifying how long records of each type must be kept and their final disposition (Division 89).

**Disposition** — The final action on records after retention: transfer to archives (permanent retention) or destruction (Division 89).

**Appraisal / archival appraisal** — The process of determining which records have enduring value and should be preserved; involves evidence, values, and context (Divisions 15/89).

**Provenance (archival)** — The documented history of a record's creation, custody, and ownership; essential for authenticity (Divisions 15/89).

**Chain of custody** — The documented sequence of who handled a record and when; critical for legal/evidentiary records (Divisions 18/89).

**Finding aid** — An archival description tool providing context and access to a collection; includes scope, arrangement, and inventory (Divisions 15/89).

**EAD (Encoded Archival Description)** — XML standard for machine-readable finding aids (Division 89).

**Arrangement and description** — The archival principles of respecting original order (respect des fonds) and provenance; the intellectual organization of records (Divisions 15/89).

**Respect des fonds** — The principle that records created by one entity should not be intermingled with another's; preserves provenance (Division 89).

**Original order** — Maintaining the order records had when created/received; aids understanding of context (Division 89).

**Digital records / electronic records** — Records in digital form; require preservation strategies beyond paper: format management, metadata, authenticity verification (Divisions 18/89).

**ERMS (Electronic Records Management System)** — Software managing digital records throughout their lifecycle: capture, classification, storage, disposition (Division 89).

**DMS (Document Management System)** — Software managing documents for creation, storage, retrieval, and collaboration; often overlaps with ERMS (Divisions 18/87).

**Evidence / record** — A record serving as proof of a transaction or event; legal systems rely on records integrity (Divisions 15/89).

## 8. Information Retrieval and Discovery Vocabularies

**Relevance** — The degree to which a retrieved item satisfies an information need; judged subjectively or by proxy measures (precision, recall) (Divisions 16/76).

**Information need / query** — The gap in knowledge prompting a search; queries are imperfect expressions of underlying needs (Division 76).

**Controlled vocabulary in IR** — Using thesauri or subject headings to normalize queries and documents, improving recall at the cost of requiring vocabulary expertise (Divisions 15/16).

**Subject indexing / abstracting** — Assigning subject terms or writing summaries to documents for retrieval; core activities of traditional libraries (Divisions 15/16/74).

**Full-text indexing** — Indexing entire document text for retrieval; enables keyword search but loses controlled-vocabulary precision (Divisions 16/76).

**Faceted search / navigation** — Search interfaces allowing users to filter results by orthogonal facets (date, type, subject); derived from faceted classification (Divisions 15/16).

**Disambiguation** — Resolving ambiguous terms (entity linking, word sense disambiguation, homonym resolution) to improve retrieval precision (Divisions 09/16).

**Query expansion / reformulation** — Adding synonyms, related terms, or translations to a query to improve recall; classic IR technique (Division 16).

**Controlled inter-vocabulary mapping** — Aligning terms across different controlled vocabularies (e.g., mapping MeSH to LCSH); enables federated search across systems (Divisions 15/16).

**Semantic interoperability** — The ability of systems to exchange information with preserved meaning; achieved via shared vocabularies, ontologies, and mappings (Divisions 15/85).

## 9. Bibliometrics and Scholarly Communication

**Bibliometrics** — The quantitative study of publication patterns: citation counts, co-authorship networks, journal impact, research frontiers (Division 13).

**Citation analysis** — Studying citation patterns to measure influence, map fields, and identify seminal works; assumes citations indicate intellectual debt (Divisions 13/15).

**Impact factor** — A journal-level metric (citations per article over 2 years); widely used but contested as a measure of quality or individual performance (Divisions 13/22).

**h-index** — An author-level metric: h papers with ≥h citations each; balances productivity and impact but favors certain fields and career stages (Division 13).

**Altmetrics** — Alternative metrics from social media, downloads, and online attention; complement but don't replace citation metrics (Division 13).

**Scholarly communication** — The system of creating, evaluating, publishing, and disseminating research: journals, conferences, preprints, peer review, repositories (Divisions 18/13).

**Peer review** — Expert evaluation of research before publication; single-blind, double-blind, and open variants exist; imperfect but foundational (Divisions 18/21).

**Serials / journals / monographs** — Publication types: serials are continuing publications (journals, magazines), monographs are standalone works (books); distinct cataloging and evaluation practices (Divisions 15/74).

**Grey literature** — Research outputs outside commercial publishing: reports, theses, working papers, government documents; requires special acquisition and evaluation (Divisions 13/18).

**Citation cartels / citation gaming** — Manipulation of citation metrics through coordinated or gratuitous citation; a recognized integrity problem (Divisions 13/22).

## 10. Knowledge Management and Information Governance

**Knowledge management (KM)** — The organizational discipline of creating, sharing, and using knowledge; KM systems include repositories, expert directories, collaboration tools (Divisions 18/86).

**Explicit vs. tacit knowledge** — Explicit knowledge is codified (documents, databases); tacit knowledge is personal, experiential, hard to articulate (Polanyi); KM must handle both (Division 86).

**Knowledge lifecycle** — The stages knowledge passes through: creation → capture → organization → sharing → application → retention → retirement (Division 90).

**Corporate memory / organizational memory** — The accumulated knowledge retained by an organization through systems, processes, and people; KM aims to preserve and leverage it (Division 86).

**Lessons learned / after-action review** — Structured processes capturing experience from projects/events for future reuse (Divisions 18/86).

**Expertise directory / yellow pages** — A system mapping who knows what in an organization; helps route questions to knowledgeable people (Division 87).

**Information governance** — The framework of policies, roles, and processes ensuring information is managed appropriately: ownership, quality, security, compliance, lifecycle (Divisions 17/85).

**Data governance** — Governance applied specifically to data assets: quality, lineage, access, privacy, retention (Divisions 13/17).

**Information lifecycle management (ILM)** — Managing information through its lifecycle: creation → active use → retention → archival/disposal; balances accessibility and cost (Divisions 15/89).

**Records disposition authority** — A schedule approved by legal/archival authorities specifying retention periods and final actions for record types (Division 89).

**Information audit / compliance** — Verifying information practices meet legal, regulatory, and policy requirements (e.g., GDPR, HIPAA, SOX) (Divisions 17/22).

## 11. Usage Notes and Caveats

- Library/archives terminology is deeply institution-specific: "catalog," "repository," "archive," and "library" have precise meanings in professional contexts that differ from common usage †.
- Metadata standards evolve rapidly: MARC→BIBFRAME, AACR2→RDA, DCMI→schema.org coexist; always specify the standard version †.
- Classification schemes embed cultural and disciplinary assumptions; no scheme is neutral, and "correct" classification is often contested †.
- Authority control and name disambiguation are ongoing challenges; automated entity resolution in AI systems faces the same problems at larger scale †.
- "Open access" has multiple definitions ( gratis vs. libre ); check whether it means free-to-read or free-to-reuse †.
- Preservation terminology distinguishes bit-level preservation from functional preservation; conflating them leads to false confidence †.
- Records management is jurisdiction-dependent: retention schedules, legal holds, and disposition authority vary by country, sector, and record type †.

## Cross-References

- Chapter 71 (KOS Foundations and Classification Systems; AIIS-15-071) — in-depth treatment of classification theory.
- Chapter 72 (Controlled Vocabularies and Authority Control; AIIS-15-072) — thesauri and authority files.
- Chapter 73 (Metadata Schemas and Crosswalks; AIIS-15-073) — metadata standards and mapping.
- Chapter 74 (Cataloging and Bibliographic Description; AIIS-15-074) — descriptive practices and standards.
- Chapter 75 (Semantic Web, Linked Data, KOS Quality; AIIS-15-075) — RDF/OWL/SKOS and quality.
- Chapter 88 (Digital Libraries; AIIS-18-088) — digital library systems and services.
- Chapter 89 (Archives, Records, Scientific Information Infrastructure; AIIS-18-089) — archival science and records management.
- Chapter 143 (InfoSci Intersections: Linguistics and Library Science; AIIS-27-143) — disciplinary intersections.

## References / Further Reading

- Chan, L. M. & Salaba, A. (eds.) (2015). *Cataloging and Classification: An Introduction* (4th ed.). Rowman & Littlefield.
- Broughton, V. (2006). *Essential Classification*. Facet Publishing.
- Hjørland, B. (2013). "Theoretical Diversity in Knowledge Organization." *Knowledge Organization* 40(6).
- Ranganathan, S. R. (1933). *Colon Classification*. Madras University Library.
- DDC: OCLC. *Dewey Decimal Classification and WebDewey*.
- LCSH: Library of Congress. *Library of Congress Subject Headings*.
- RDA: Joint Steering Committee for Development of RDA. *RDA Toolkit*.
- FRBR: IFLA. *Functional Requirements for Bibliographic Records* (1998).
- BIBFRAME: Library of Congress. *BIBFRAME Specifications*.
- PREMIS: Library of Congress. *PREMIS Data Dictionary*.
- OAIS: CCSDS. *Reference Model for an Open Archival Information System* (ISO 14721).
- CoreTrustSeal: *CoreTrustSeal Requirements*.
- DACS: Society of American Archivists. *Describing Archives: A Content Standard*.
- ISAD(G): International Council on Archives. *General International Standard Archival Description*.
- EAD: Society of American Archivists. *Encoded Archival Description*.
- Zeng, M. L. & Qin, J. (2008). *Metadata*. ALA Neal-Schuman.
- Milner, T. & Dooley, J. (2015). *Scholarly Communication: Preparing for the Next Revolution*. Facet.
- Garfield, E. (1979). *Citation Indexing: Its Theory and Application in Science, Technology, and Humanities*. Wiley.
- Borgman, C. L. (1999). *From Gutenberg to the Global Information Infrastructure*. MIT Press.
- Buckland, M. K. (1991). *Information and Information Systems*. Greenwood.
