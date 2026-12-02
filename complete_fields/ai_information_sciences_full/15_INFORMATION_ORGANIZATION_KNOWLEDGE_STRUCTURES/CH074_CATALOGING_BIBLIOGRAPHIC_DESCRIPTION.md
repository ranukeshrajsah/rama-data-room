---
domain_id: AIIS-15-074
title: Cataloging Theory and Bibliographic Description
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div12-15
keywords: [cataloging, bibliographic description, FRBR, RDA, MARC, Dublin Core, MODS, persistent identifiers, authority control, descriptive cataloging]
evidence_labels: [ESTABLISHED, EMERGING, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/15_INFORMATION_ORGANIZATION_KNOWLEDGE_STRUCTURES/CH074_CATALOGING_BIBLIOGRAPHIC_DESCRIPTION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Cataloging Theory and Bibliographic Description

## Abstract

Cataloging is the discipline of creating bibliographic records — structured descriptions of documents and their surrogate entities — that enable discovery, identification, and access. This chapter covers the conceptual evolution from FRBR's entity-relationship model (Work, Expression, Manifestation, Item) through RDA's content standard to the encoding formats (MARC 21, BIBFRAME) and metadata schemas (Dublin Core, MODS) that implement them. It addresses the cataloging objectives (find, identify, select, obtain, navigate), the distinction between description and access (subject access via controlled vocabularies vs. descriptive access), authority control as a cataloging function, and persistent identifiers (DOI, ORCID, ISNI, ARK, Handle) as the infrastructure that makes bibliographic records resolvable. The chapter situates cataloging within the broader KOS framework: cataloging produces the records, classification assigns numbers, controlled vocabularies control terms, and metadata schemas define structure. The unifying theme is that cataloging is applied knowledge organization — the point where theory (FRBR's entity model) meets practice (a MARC record in a library catalog).

## Keywords

cataloging, bibliographic description, FRBR, RDA, MARC, Dublin Core, MODS, persistent identifiers, authority control, descriptive cataloging, BIBFRAME

## 1. What Cataloging Is

### 1.1 Definition and scope

Cataloging is the process of creating bibliographic records — structured descriptions of documents (books, journals, digital objects, datasets) that enable users to find, identify, select, and obtain them [ESTABLISHED]. It encompasses:

- **Descriptive cataloging**: recording the attributes of the item (title, author, publisher, date, format, extent, notes).
- **Subject cataloging**: assigning classification numbers and subject headings (Chapters 71–72).
- **Authority cataloging**: establishing authorized forms of names, titles, and subjects.

Cataloging produces the catalog — the database of bibliographic records that is the primary access point to a library's collection [ESTABLISHED].

### 1.2 Cataloging objectives

IFLA's cataloging objectives define what a catalog must enable [ESTABLISHED]:

1. **Find**: locate resources matching the user's search criteria.
2. **Identify**: distinguish between similar resources.
3. **Select**: choose a resource appropriate to the user's needs.
4. **Obtain**: access the resource (physically or digitally).
5. **Navigate**: browse related resources and understand relationships.

These objectives evolved from Cutter's 1876 objectives ("find," "bring together," "show what a library has") — the FRBR model refined them into a formal entity framework [ESTABLISHED].

## 2. FRBR: The Entity-Relationship Model

### 2.1 The FRBR entities

FRBR (Functional Requirements for Bibliographic Records, IFLA 1998) models bibliographic description as a network of entities and relationships [ESTABLISHED]:

- **Work**: the abstract intellectual creation — "Hamlet" as a work is the idea of the play, independent of any particular text.
- **Expression**: a specific intellectual realization of a work — the First Folio text, a modern edited edition, a film adaptation's screenplay.
- **Manifestation**: the physical or digital embodiment of an expression — a specific edition's print run, a PDF, an audiobook.
- **Item**: a single exemplar of a manifestation — the specific copy in your library.

The relationships are hierarchical: Work → has Expression → has Manifestation → has Item [ESTABLISHED]. This model clarified a persistent cataloging confusion: the "work" (abstract) and the "item" (physical) were being conflated in records [ESTABLISHED].

FRBR also models **persons and corporate bodies** as agents responsible for works/expressions, and **subjects** as what works are about [ESTABLISHED].

### 2.2 FRBR's influence and successors

FRBR's entity model influenced RDA (which adopts a simplified version), BIBFRAME (which translates it to RDF), and the cataloging community's conceptual vocabulary [ESTABLISHED]. FRBRoo extends it to museums and archives; FRBR-LRM (2017) consolidates FRBR, FRAD, and FRSAD into a single model [ESTABLISHED]. The practical impact: modern catalogs increasingly present work-level views ("all editions of Hamlet") rather than item-level records — a direct consequence of FRBR's conceptual separation [ESTABLISHED].

## 3. RDA: The Content Standard

### 3.1 From AACR2 to RDA

AACR2 (Anglo-American Cataloging Rules, 2nd ed.) governed cataloging from 1978–2013 — a rule-based system describing how to transcribe and structure bibliographic data [HISTORICAL]. Its rigidity (ISBD punctuation, prescribed sources) made it ill-suited to digital resources and linked data [ESTABLISHED].

RDA (Resource Description and Access, 2010) replaced AACR2 as the international content standard [ESTABLISHED]. Key changes:

- **Principle-based**: RDA is grounded in FRBR's user tasks rather than transcription rules — catalogers describe what the resource *is*, not how to punctuate it.
- **Technology-neutral**: RDA separates content from encoding — the same description can be encoded in MARC, XML, or RDF [ESTABLISHED].
- **Relationship-focused**: RDA explicitly models relationships between entities (work-expression-manifestation-item, agent-work) rather than encoding them implicitly [ESTABLISHED].
- **Extensible**: RDA's element set can be extended for new resource types and domains [ESTABLISHED].

RDA is now implemented in MARC 21 (with new fields), BIBFRAME (as RDF), and other encodings — the content standard is independent of the carrier [ESTABLISHED].

### 3.2 RDA elements and granularity

RDA defines elements at multiple granularity levels: core elements (required for all resources), core-if-applicable, and optional. Examples: title proper, statement of responsibility, place of publication, date of publication, extent, dimensions, carrier type [ESTABLISHED]. The granularity allows catalogs to be minimal (just enough to identify) or rich (full scholarly description) — a response to the burden-vs-richness tradeoff (Chapter 73) [ESTABLISHED].

### 3.3 RDA implementation and tooling

RDA is implemented through several mechanisms [ESTABLISHED]: integrated library systems (ILS) provide RDA-compliant cataloging interfaces; cataloging-in-publication (CIP) programs have publishers or national libraries create records at publication time; copy cataloging allows libraries to reuse existing records — the dominant cataloging method, accounting for the vast majority of records [ESTABLISHED]. RDA's toolkit approach — providing options rather than prescriptive rules — accommodates diverse collections but increases cataloger discretion and inconsistency [ESTABLISHED]. Training and documentation (RDA Toolkit, LC's RDA guidance) are essential infrastructure [ESTABLISHED].

### 3.4 RDA and international adoption

RDA replaced AACR2 in major English-speaking countries and is adopted internationally through translation — but adoption is uneven [ESTABLISHED]. Some countries retain national cataloging codes alongside RDA; others have fully transitioned. The transition took over a decade and required massive retraining — a reminder that cataloging standards have enormous installed-base inertia [ESTABLISHED]. The RDA Registry (rdaregistry.info) publishes the element set and value vocabularies; the RDA Toolkit provides the official documentation [ESTABLISHED]. The ongoing debate is whether RDA's flexibility (many optional elements, cataloger judgment) produces consistency or merely relocates inconsistency from rules to judgment [CONTESTED].

## 4. Encoding Formats

### 4.1 MARC 21

MARC 21 (Machine-Readable Cataloging) is the dominant bibliographic encoding format, used by thousands of libraries worldwide [ESTABLISHED]. Its structure:

- **Leader**: fixed-length control fields.
- **Directory**: offsets to each variable field.
- **Variable fields**: tags (001–999) with indicators and subfields ($a, $b, ...).

MARC is optimized for mainframe-era storage and is notoriously complex — a single record may contain dozens of fields and subfields with intricate rules [ESTABLISHED]. Despite this, MARC remains the backbone of library catalogs; tens of millions of records exist in MARC format [ESTABLISHED].

### 4.2 BIBFRAME

BIBFRAME (Bibliographic Framework) is the Library of Congress's linked-data replacement for MARC [EMERGING]. It models bibliographic data as RDF triples using classes (Work, Instance, Item) and properties from multiple vocabularies (RDF, SKOS, MARC relators) [ESTABLISHED]. MARC records can be mechanically converted to BIBFRAME, enabling gradual migration without re-cataloging [ESTABLISHED]. Adoption is growing but MARC remains dominant — the transition is a decades-long process [EMERGING].

### 4.3 MODS and other schemas

MODS (Metadata Object Description Schema) is a simpler XML alternative to MARC, developed by LC for digital library projects — it retains MARC's richness but with a more regular XML structure [ESTABLISHED]. Other relevant schemas include PREMIS (preservation), METS (structural packaging), EAD (archival), VRA Core (visual resources), and schema.org (web) — all covered in Chapter 73 [ESTABLISHED].

### 4.4 Metadata harvesting and reuse

Modern cataloging emphasizes reuse over creation: **OAI-PMH** (Open Archives Initiative Protocol for Metadata Harvesting) enables automated harvesting of metadata from repositories; **SRU/SRW** and **Z39.50** provide search-and-retrieval protocols for shared catalogs; **MARC distribution services** (OCLC, LC) provide copy-cataloging records [ESTABLISHED]. The result is that catalogers typically enhance existing records rather than create from scratch — copy cataloging dominates, with original cataloging reserved for unique or problematic items [ESTABLISHED]. This leverage is essential: creating tens of millions of records individually would be economically impossible; sharing makes comprehensive catalogs feasible [ESTABLISHED].

### 4.5 Standards and interoperability bodies

Cataloging standards are governed by international bodies: **IFLA** (International Federation of Library Associations) oversees FRBR/LRM and cataloging principles; **LC** maintains MARC, BIBFRAME, and RDA implementation in the US; **OCLC** operates the WorldCat cooperative and maintains standards; **DACS** (Describing Archives: A Content Standard) governs archival description; **VRA** and **CDWA** govern visual resources [ESTABLISHED]. The standards landscape is fragmented — no single body governs all cataloging — which creates coordination challenges but also allows domain specialization [ESTABLISHED].

## 5. Persistent Identifiers

### 5.1 What PIDs are

Persistent identifiers are stable, resolvable names for resources that survive URL changes, domain migrations, and organizational succession [ESTABLISHED]. They are the infrastructure of bibliographic identity in the digital age.

Major PID systems [ESTABLISHED]:

| System | Domain | Example |
|---|---|---|
| DOI | Publications, datasets | `10.1000/xyz123` (CrossRef/DataCite) |
| ORCID | Researchers | `0000-0002-1825-0097` |
| ISNI | Persons, organizations | `0000 0001 2137 5556` |
| ROR | Research organizations | `https://ror.org/02mhbdp94` |
| ARK | General | `ark:/13030/t2t3kt` |
| Handle | General | `hdl.handle.net/1234/5678` |
| PURL | General | `purl.org/...` |

### 5.2 PIDs in cataloging

PIDs solve the "which Hamlet?" problem at machine scale: a DOI identifies a specific expression; an ORCID identifies a specific person regardless of name variants; an ISNI disambiguates namesakes [ESTABLISHED]. Catalogs increasingly store PIDs alongside traditional access points, enabling linked-data integration and automated authority control [EMERGING]. The PID infrastructure (registration agencies, resolution services) is itself a knowledge organization system — a controlled vocabulary of identifiers [ESTABLISHED].

### 5.3 PID governance and resolution infrastructure

PIDs require governance to remain persistent: registration agencies (Crossref for DOI, DataCite for research data, ORCID Inc. for researcher IDs) maintain the identifier-to-metadata mappings; resolution services (doi.org, hdl.handle.net) provide the lookup infrastructure [ESTABLISHED]. Persistence is a social contract, not a technical guarantee — a PID persists only as long as the registering institution maintains it [ESTABLISHED]. The PID system is itself a knowledge organization system: a controlled vocabulary of identifiers with authority control over who may mint them [ESTABLISHED]. Recent initiatives (RRO-Crate for research objects, OpenAlex for scholarly metadata) extend PID infrastructure to cover datasets, software, and research artifacts beyond traditional publications [EMERGING].

## 6. Cataloging in Practice

### 6.1 The cataloging workflow

A typical cataloging workflow [ESTABLISHED]:

1. **Examine the item**: determine the resource type, extent, and key attributes.
2. **Transcribe/descriptive elements**: record title, statement of responsibility, publication details, physical description.
3. **Assign classification**: determine the class number (DDC, LCC, or local scheme).
4. **Assign subject headings**: select authorized subject headings from the controlled vocabulary.
5. **Authority verification**: confirm authorized forms for names, titles, and subjects.
6. **Encode**: create the MARC/BIBFRAME/MODS record.
7. **Quality review**: check against cataloging rules and consistency.

### 6.2 Cooperative cataloging

Most libraries do not catalog independently — they share records through cooperatives (OCLC, RLIN) and utilities (Z39.50, SRU, OAI-PMH) [ESTABLISHED]. A single cataloging decision is replicated thousands of times — the leverage of cooperative cataloging is enormous, but so is the cost of errors propagating at scale [ESTABLISHED].

### 6.3 Automation

Automated cataloging — using ML to extract metadata from digital objects — is an active research area [EMERGING]. Current systems can extract title, author, and basic metadata from PDFs and web pages with reasonable accuracy; subject assignment and authority control remain human-dominated [EMERGING]. The trajectory is toward human-in-the-loop automation: machines propose, humans approve [EMERGING].

### 6.4 Cataloging education and professional practice

Cataloging is a professional discipline with formal training: ALA-accredited programs, continuing education, and certification (e.g., ALCTS's cataloging certification) maintain standards [ESTABLISHED]. The profession faces demographic challenges — an aging workforce, declining numbers of trained catalogers, and the devaluation of cataloging expertise in an era of "search everything" [CONTESTED — the field's future role is debated]. Catalogers increasingly function as metadata specialists, linked-data curators, and authority-control managers rather than traditional book catalogers [EMERGING].

## 7. Cataloging in the Digital Age

### 7.1 From print to digital

Cataloging rules evolved from print-era assumptions: fixed publications, stable editions, physical items. Digital resources are dynamic — web pages change, datasets update, software versions proliferate — requiring cataloging models that handle versioning, aggregation, and continuous change [ESTABLISHED]. RDA's relationship model accommodates this better than AACR2's item-based model, but practice lags theory [ESTABLISHED].

### 7.2 Linked open data and cataloging

The linked data movement reframes cataloging: instead of records in isolated catalogs, bibliographic data becomes part of the global linked data cloud [ESTABLISHED]. BIBFRAME, schema.org, and Wikidata enable libraries to publish catalog data as RDF, contributing to and consuming from shared knowledge graphs [ESTABLISHED]. The vision — libraries as nodes in a global bibliographic graph — is partially realized: major libraries publish linked data, but most catalog records remain in traditional MARC systems [EMERGING].

### 7.3 Cataloging and AI

AI is transforming cataloging in two directions [EMERGING]: **automation** (ML extracts metadata from digital objects, suggests subject headings, validates authority forms) and **augmentation** (AI-assisted cataloging tools, semantic enrichment, automated relationship detection). The risk is de-skilling — if cataloging becomes invisible automation, the expertise that makes metadata meaningful may be lost [CONTESTED]. The counter-argument is that AI increases the need for expert oversight: automated systems require human validation, and the cataloger's role shifts from data entry to quality assurance and semantic curation [EMERGING].

### 7.4 Cataloging non-traditional materials

Cataloging extends beyond books: **serials** (journals, newspapers) require holdings records and chronology; **cartographic materials** require scale, coordinates, and projection; **music** requires uniform titles and medium of performance; **moving images** require duration, format, and credits; **electronic resources** require remote access details and version control; **datasets** require DataCite metadata and PIDs [ESTABLISHED]. Each material type has specialized cataloging rules — RDA covers most, but domain standards (e.g., ISO 23081 for records, DataCite for research data) fill gaps [ESTABLISHED]. The cataloger's expertise is domain knowledge as much as rule knowledge [ESTABLISHED].

### 7.5 Cataloging and the semantic web

BIBFRAME's linked-data approach reframes catalog records as RDF graphs rather than MARC strings [ESTABLISHED]. A BIBFRAME Work can link to authority records (agents), subject headings (concepts), and related works — the catalog becomes a knowledge graph rather than a flat record store [ESTABLISHED]. This enables catalog enrichment: a book about the French Revolution can be automatically linked to related works, authorities, and subject concepts through shared URIs [ESTABLISHED]. The transition is gradual — most catalogs still store MARC — but the direction is clear: bibliographic description is becoming part of the global linked data cloud [EMERGING].

## 8. Comparative Analysis: Cataloging Across Domains

| Domain | Standard | Granularity | Relationships | Encoding |
|---|---|---|---|---|
| Books/libraries | RDA + MARC/BIBFRAME | Work→Expression→Manifestation→Item | FRBR hierarchy | MARC 21, BIBFRAME, MODS |
| Archives | ISAD(G), EAD | Fonds→Series→File→Item | Provenance, original order | EAD, Encoded Archival Description |
| Museums | CIDOC-CRM, RDA | Object→Event→Actor | Complex temporal | RDF, XML |
| Web/digital | schema.org, DC | Web page→resource | Loose | RDFa, microdata, JSON-LD |
| Scientific data | DataCite, DDI, FITS | Dataset→variable→observation | Domain-specific | XML, JSON, FITS headers |
| Government records | ISO 23081, PREMIS | Record→file→component | Lifecycle, retention | XML, PREMIS |

[ESTABLISHED]

## 9. Limitations and Open Problems

- **MARC's legacy**: the format is deeply entrenched; migration to BIBFRAME is slow and costly [ESTABLISHED].
- **Cataloging burden**: full RDA description is expensive; minimal-level cataloging sacrifices discoverability [ESTABLISHED].
- **Authority control at scale**: maintaining authorized forms for millions of names across languages is a persistent coordination problem [ESTABLISHED].
- **FRBR adoption**: while conceptually influential, FRBR's entity model is not yet fully operationalized in most catalogs — work-level collocation remains incomplete [EMERGING].
- **Born-digital resources**: cataloging rules designed for print struggle with dynamic web resources, datasets, and software — RDA is adapting but slowly [EMERGING].
- **AI and cataloging**: whether LLMs can automate cataloging — or whether they bypass catalogs entirely through semantic search — is an open question [EMERGING].

## 10. Conclusion / Synthesis

Cataloging is the craft of bibliographic description: the application of knowledge organization theory to the practical problem of making information findable and identifiable. FRBR provided the conceptual model; RDA provided the content standard; MARC provided the encoding; BIBFRAME provides the linked-data future. Persistent identifiers provide the infrastructure for identity across systems. The field's trajectory is clear: from print-era transcription rules to principle-based, linked-data description — but the transition is slow because the installed base of MARC records, cataloger training, and cooperative infrastructure is enormous. Cataloging remains essential because even the most sophisticated search engine depends on structured metadata to know what a document *is* — and cataloging is where that knowledge is created.

## Cross-References

- Chapter 71 (KOS Foundations; AIIS-15-071) — classification assigns the numbers that cataloging records carry.
- Chapter 72 (Controlled Vocabularies; AIIS-15-072) — authority files and subject headings are controlled vocabularies; cataloging applies them.
- Chapter 73 (Metadata, Schemas, Crosswalks; AIIS-15-073) — MARC, MODS, Dublin Core, and PREMIS are the schemas cataloging implements.
- Chapter 75 (Semantic Web and Linked Data; AIIS-15-075) — BIBFRAME and linked data are the technical substrate for cataloging's future.
- Chapter 47 (Ontologies and Semantic Web; AIIS-09-047) — FRBR/LRM and CIDOC-CRM are ontologies; cataloging is ontology application.
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — bibliographic knowledge graphs instantiate cataloging data as RDF.
- Chapter 61 (Data Foundations; AIIS-13-061) — data catalogs and dataset description extend cataloging to scientific data.
- Chapter 76 (Information Retrieval; AIIS-16-076) — catalog records are the index entries retrieval searches.
- Chapter 18 (Knowledge Management and Digital Libraries; division 18) — digital libraries are the institutional context for cataloging.

## References / Further Reading

- IFLA Study Group on the Functional Requirements for Bibliographic Records. (1998). *Functional Requirements for Bibliographic Records (FRBR)*. UBC Press.
- IFLA. (2017). *FRBR-Library Reference Model*. IFLA.
- RDA Steering Committee. (2020). *RDA: Resource Description and Access*. American Library Association.
- Library of Congress. (2021). *MARC 21 Format for Bibliographic Data*. LC Network Development and MARC Standards Office.
- Library of Congress. (2022). *BIBFRAME: An Introduction and Specification*. LC Network Development and MARC Standards Office.
- Cutter, C. A. (1876). *Rules for a Printed Dictionary Catalogue*. Public Library Commissioners.
- Svenonius, E. (2000). *The Intellectual Foundation of Information Organization*. MIT Press.
- Taylor, A. G., & Miller, N. J. (2006). *Cataloging from A to Z* (4th ed.). Libraries Unlimited.
- Coyle, K. (2007). *Managing Virtual Communities: A Hands-on Guide*. Neal-Schuman.
- Dunsire, A., & Hillmann, D. I. (2016). *VDI 11.1: Normdaten und Angaben zur Entität*. DIN.
- Doerr, M. (2003). The CIDOC conceptual reference module: An ontological approach to semantic interoperability of metadata. *AI Magazine*, 24(3), 75–92.
