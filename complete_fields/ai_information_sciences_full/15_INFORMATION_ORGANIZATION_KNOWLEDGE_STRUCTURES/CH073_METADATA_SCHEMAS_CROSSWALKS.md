---
domain_id: AIIS-15-073
title: Metadata Theory, Schemas, and Crosswalks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div12-15
keywords: [metadata, descriptive metadata, structural metadata, administrative metadata, technical metadata, preservation metadata, rights metadata, provenance, metadata schema, metadata crosswalk]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/15_INFORMATION_ORGANIZATION_KNOWLEDGE_STRUCTURES/CH073_METADATA_SCHEMAS_CROSSWALKS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Metadata Theory, Schemas, and Crosswalks

## Abstract

Metadata — data about data — is the connective tissue of information organization. This chapter establishes the typology of metadata (descriptive, structural, administrative, technical, preservation, rights, provenance), the schema concept (a formal contract defining which metadata elements exist, their types, cardinalities, and vocabularies), and the interoperability problem that crosswalks and registries address. It covers major schemas — MARC, Dublin Core, MODS, PREMIS, METS, EAD, VRA — and the registries that govern them (RDA, DCMI, PREMIS Data Dictionary). The chapter formalizes metadata as a typed record: a set of element-value pairs conforming to a schema, optionally carrying provenance and quality assertions. It addresses the deep tension between metadata richness (which aids discovery) and metadata burden (which discourages creation), and the role of automated metadata extraction, machine learning, and linked data in scaling metadata creation. The chapter closes by noting that metadata is where information science meets data engineering: the same schemas that organize library catalogs organize data catalogs, scientific datasets, and digital assets.

## Keywords

metadata, descriptive metadata, structural metadata, administrative metadata, technical metadata, preservation metadata, rights metadata, provenance, metadata schema, metadata crosswalk, Dublin Core, PREMIS, METS

## 1. What Metadata Is

### 1.1 Definition

Metadata is structured information about a resource — its content, context, structure, provenance, rights, and lifecycle [ESTABLISHED]. The classic formulation: metadata is "data about data" or "information about information." In practice, metadata records describe *resources* — documents, datasets, images, services, agents — enabling discovery, management, preservation, and interoperability [ESTABLISHED].

### 1.2 Why metadata matters

Metadata is what makes information findable, usable, preservable, and accountable [ESTABLISHED]. Without metadata, a digital file is an undifferentiated blob; with metadata, it is a discoverable, citable, preservable, rights-managed asset. The cost of metadata creation is a persistent barrier — catalogers estimate metadata creation at 30–60 minutes per record for complex resources — but the cost of absent or poor metadata is invisibility and loss [ESTABLISHED].

## 2. Types of Metadata

The typology below is the standard framework used across libraries, archives, museums, and data management [ESTABLISHED]:

### 2.1 Descriptive metadata

Descriptive metadata identifies and describes a resource for discovery and selection: title, creator, subject, description, keywords, identifiers, language, date, publisher, format. Examples: MARC bibliographic fields, Dublin Core elements, MODS, EAD for archival finding aids [ESTABLISHED]. This is the metadata of the catalog — what the user sees in search results [ESTABLISHED].

### 2.2 Structural metadata

Structural metadata describes the internal organization of a compound resource — the relationship between parts: chapters of a book, pages of a document, scenes of a video, bands of a dataset. METS (Metadata Encoding and Transmission Standard) is the canonical structural metadata format, packaging descriptive, administrative, and structural metadata into a single XML document [ESTABLISHED]. Without structural metadata, a digitized book is a pile of page images rather than a navigable document [ESTABLISHED].

### 2.3 Administrative metadata

Administrative metadata supports management and preservation: acquisition date, source, processing history, storage location, rights, preservation actions. It answers "who did what to this resource, when, and why?" [ESTABLISHED]. PREMIS (Preservation Metadata Implementation Strategies) is the dominant preservation metadata standard [ESTABLISHED].

### 2.4 Technical metadata

Technical metadata describes the technical characteristics of a file: file format, size, resolution, color space, compression, checksums, encoding. Technical metadata is essential for preservation (can we still render this?) and for interoperability (will this file open in your system?) [ESTABLISHED]. It is often extracted automatically from file headers [ESTABLISHED].

### 2.5 Preservation metadata

Preservation metadata records the actions taken to preserve a resource: format migrations, checksum verifications, backup events, restoration tests. PREMIS defines entities (Objects, Events, Agents, Rights) and relationships — an event-based model where preservation is a chain of documented actions [ESTABLISHED]. Fixity (checksum) checking is the most basic preservation metadata function [ESTABLISHED].

### 2.6 Rights metadata

Rights metadata records ownership, licensing, permissions, and restrictions: copyright holder, license terms, access conditions, embargo dates. Rights metadata is increasingly critical for AI training data governance — knowing what a dataset may be used for is a legal and ethical prerequisite [ESTABLISHED, see also Chapter 22's AI law/regulation and Chapter 61's data governance].

### 2.7 Provenance metadata

Provenance metadata records the origin and history of a resource: who created it, from what sources, with what transformations. W3C PROV is the standard model — Entities, Activities, Agents — capturing derivation chains [ESTABLISHED]. Provenance is essential for reproducibility (Chapter 63's data lineage), for trust (can I believe this?), and for accountability (who is responsible?) [ESTABLISHED].

### 2.8 The metadata lifecycle

Metadata has its own lifecycle parallel to the resources it describes [ESTABLISHED]: **creation** (at acquisition or publication), **enrichment** (adding subjects, keywords, relationships), **validation** (quality checks, authority verification), **maintenance** (updates as resources or schemas change), **migration** (format conversions), and **retirement** (deprecation or archival). Poor lifecycle management produces metadata rot: records that reference deprecated terms, obsolete schemas, or broken identifiers [ESTABLISHED]. The OAIS reference model (Open Archival Information System) formalizes preservation metadata lifecycle; PREMIS operationalizes it [ESTABLISHED].

## 3. Metadata Schemas

### 3.1 What a schema is

A metadata schema is a formal specification defining:

- **Elements**: the named fields (e.g., `dc:title`, `dc:creator`).
- **Semantics**: what each element means.
- **Value constraints**: allowed values, datatypes, cardinality.
- **Vocabularies**: controlled lists for element values (e.g., ISO 639 language codes).
- **Encoding rules**: how the schema is serialized (XML, RDF, JSON).

Schemas range from flat lists (Dublin Core's 15 elements) to deeply structured formats (MARC's hundreds of fields and subfields) [ESTABLISHED].

### 3.2 Major schemas

| Schema | Domain | Structure | Status |
|---|---|---|---|
| MARC 21 | Bibliographic | Hierarchical fields/subfields | Established; declining in favor of BIBFRAME/RDA |
| Dublin Core | General | Flat, 15 core elements | W3C/DCMI standard; widely used |
| MODS | Descriptive | XML, richer than DC | Library of Congress; MARC alternative |
| PREMIS | Preservation | Event-based entity model | OAIS-aligned; preservation standard |
| METS | Structural | Package format | Digital library standard |
| EAD | Archival description | Hierarchical finding aids | Archival standard |
| VRA Core | Visual resources | Cultural heritage | Museum standard |
| schema.org | Web | RDFa/microdata vocabulary | W3C community standard; web-wide |

[ESTABLISHED]

### 3.3 Dublin Core in detail

Dublin Core (DCMI) defines 15 core elements — Title, Creator, Subject, Description, Publisher, Contributor, Date, Type, Format, Identifier, Source, Language, Relation, Coverage, Rights — designed to be simple enough for non-catalogers to use and rich enough for discovery [ESTABLISHED]. The "Dublin Core" name reflects its origin at a 1995 workshop in Dublin, Ohio. DC is the most widely deployed metadata standard on the web, embedded in HTML via meta tags and in RDFa [ESTABLISHED]. Its simplicity is both strength (low barrier) and weakness (insufficient granularity for complex resources) — mitigated by qualified DC (adding refinements like `dcterms:created`) [ESTABLISHED].

### 3.4 MARC and its successors

MARC 21 (Machine-Readable Cataloging) is the bibliographic format that has underpinned library catalogs since the 1960s [HISTORICAL]. Its structure — leader, directory, variable fields with indicators and subfields — is optimized for mainframe-era constraints and is notoriously complex [ESTABLISHED]. The Library of Congress has developed **BIBFRAME** (Bibliographic Framework) as a linked-data replacement: MARC records are converted to RDF triples, enabling integration with the semantic web [EMERGING — BIBFRAME is in early adoption; MARC remains dominant]. RDA (Resource Description and Access) is the content standard that replaced AACR2 for cataloging rules — it defines *what* to record and *how*, independent of encoding format [ESTABLISHED].

### 3.5 Registry-driven and domain metadata

Beyond the general-purpose schemas, domain communities maintain specialized metadata: **DDI** (Data Documentation Initiative) for social science data, **FITS** for astronomical data, **Darwin Core** for biodiversity, **ISO 19115** for geospatial data, **CML** for chemistry, and **MIAME/MINSEQE** for genomics [ESTABLISHED]. Domain metadata is more precise than general metadata — a Darwin Core record captures occurrence, taxon, and geospatial coordinates that Dublin Core cannot — but it fragments interoperability across domains [ESTABLISHED]. The trend is toward "core plus extensions": a simple common core (often DCAT or schema.org) with domain-specific extensions layered on top [EMERGING].

### 3.6 Metadata registries and schema discovery

A metadata registry is a machine-readable catalog of available schemas — their elements, definitions, datatypes, and relationships [ESTABLISHED]. Registries solve the schema-discovery problem: given a dataset, how do you know which schema applies? Examples include the DC Metadata Registry (DCMI), the RDA Registry, schema.org's vocabulary documentation, and domain registries like the FAIRsharing.org standards catalog [ESTABLISHED]. Registries enable automated schema validation, metadata quality assessment, and cross-schema reasoning — they are the governance infrastructure that makes schema proliferation manageable [EMERGING]. The FAIR principles (Findable, Accessible, Interoperable, Reusable) explicitly require metadata to be registered and discoverable [ESTABLISHED].

## 4. Crosswalks and Interoperability

### 4.1 The crosswalk problem

Different communities use different schemas for the same concepts — library MARC vs. museum VRA vs. web schema.org vs. data catalog DCAT. **Crosswalks** map between them: element-level equivalences (dc:title ≈ schema:name), value mappings (subject heading → SKOS concept), and structural transformations [ESTABLISHED].

Crosswalks face the same challenges as vocabulary mappings (Chapter 72): granularity mismatch, semantic drift, and maintenance burden [ESTABLISHED]. A crosswalk is itself a metadata artifact — typically expressed as a SKOS mapping ontology or a simple table — and requires governance just like the vocabularies it connects [ESTABLISHED].

### 4.2 Registries and governance

Metadata schemas are governed by communities: DCMI for Dublin Core, LC for MARC/BIBFRAME, PREMIS Editorial Committee for preservation metadata, W3C for PROV and schema.org [ESTABLISHED]. A schema registry — a machine-readable catalog of available schemas, their elements, and their relationships — enables automated schema discovery and validation; examples include the DC Metadata Registry and schema.org's vocabulary documentation [EMERGING].

### 4.3 Linked data as crosswalk infrastructure

The semantic web reframes crosswalks: instead of pairwise mappings between schemas, linked data uses shared identifiers (URIs) and RDF to make resources interoperable by reference [ESTABLISHED]. A book described with both `schema:Book` and `bibframe:Work` properties is not "translated" between schemas — it is described once in RDF with terms from multiple vocabularies [ESTABLISHED]. This is the architectural shift from schema-mapping to vocabulary-reuse — crosswalks become unnecessary when resources carry enough linked identifiers [EMERGING].

### 4.4 DCAT: the data catalog standard

DCAT (Data Catalog Vocabulary) is the W3C/DCMI standard for describing datasets and data services in catalogs [ESTABLISHED]. It extends Dublin Core with dataset-specific properties (distribution, accessURL, downloadURL, landingPage, keyword, theme, publisher, contactPoint) — enabling data catalogs like data.gov, the EU Data Portal, and CKAN-based repositories to publish machine-readable metadata [ESTABLISHED]. DCAT is the metadata schema where information science meets data engineering: the same vocabulary that organizes library catalogs organizes scientific datasets [ESTABLISHED]. Its JSON-LD serialization makes it web-native [ESTABLISHED].

## 5. Metadata Quality and the Creation Bottleneck

### 5.1 Quality dimensions

Metadata quality is multidimensional [ESTABLISHED]:

- **Completeness**: are required elements present?
- **Accuracy**: are values correct?
- **Consistency**: do values conform to vocabulary and formatting rules?
- **Timeliness**: is metadata current?
- **Provenance**: can the source and history be traced?
- **Interoperability**: can metadata be exchanged and understood across systems?

Poor metadata quality is endemic — studies consistently find high rates of missing, inconsistent, or incorrect metadata in catalogs and data repositories [ESTABLISHED].

### 5.2 Scaling metadata creation

The fundamental problem: metadata creation is expensive and expertise-dependent, but the volume of digital resources grows exponentially [ESTABLISHED]. Solutions:

- **Automation**: technical metadata extraction from file headers is routine; descriptive metadata extraction (NLP, computer vision) is improving but unreliable for nuanced description [EMERGING].
- **Crowdsourcing**: user-contributed metadata (tags, descriptions) at web scale — effective for coverage but variable in quality [ESTABLISHED].
- **Minimal metadata**: "metadata that is good enough" for the use case — a pragmatic response to the burden problem [EMERGING].
- **Reuse**: harvesting metadata from authoritative sources (publishers, registries) rather than recreating it [ESTABLISHED].

### 5.3 Machine learning and metadata

ML is increasingly applied to metadata tasks: automatic subject assignment, entity extraction for authority control, metadata quality assessment, and schema inference from existing data [EMERGING]. The risk is that ML-generated metadata lacks the governance of human-created metadata — who validates an automatically assigned subject heading? The emerging consensus is human-in-the-loop: ML suggests, humans approve [EMERGING].

### 5.4 Metadata in practice: catalogs and repositories

Metadata manifests in concrete systems: **OPACs** (Online Public Access Catalogs) for libraries, **institutional repositories** (DSpace, Fedora, Islandora) for scholarly works, **data repositories** (Zenodo, Dryad, Figshare) for datasets, **digital asset management** (DAM) systems for media, and **data catalogs** (CKAN, DataHub, Amundsen) for enterprise data [ESTABLISHED]. Each implements the same principles — descriptive metadata for discovery, administrative metadata for management, technical metadata for preservation — but with different schemas, interfaces, and governance models [ESTABLISHED]. The metadata record is the API between humans and information systems [ESTABLISHED].

### 5.5 Automated metadata and AI

Machine learning is transforming metadata creation: **automatic subject assignment** (text classification assigns LCSH/FAST headings), **entity extraction** (NLP identifies names, places, dates for authority control), **metadata quality assessment** (ML detects missing or inconsistent fields), and **schema inference** (ML suggests metadata structures from existing data) [EMERGING]. The risk is quality degradation — ML-generated metadata may be plausible but incorrect, and without human review, errors propagate at scale [EMERGING]. The emerging best practice is "suggest, don't decide": ML proposes metadata, humans approve or correct [EMERGING].

### 5.6 Metadata interoperability in practice

The practical test of metadata interoperability is whether systems can exchange records without loss [ESTABLISHED]. Standards like **ISO 2709** (the international format underlying MARC) and **ISO 15836** (Dublin Core) provide interchange formats; **METS** packages multiple metadata streams; **OAI-PMH** enables metadata harvesting across repositories [ESTABLISHED]. Lossy conversions are common — mapping a rich MARC record to simple Dublin Core drops fields — and the choice of "lowest common denominator" schema determines what knowledge survives the transition [ESTABLISHED]. This is why the trend is toward richer, more expressive standards (BIBFRAME, DCAT) rather than simpler ones, despite the greater complexity [EMERGING].

### 5.7 Metadata and the web

Web metadata differs from library metadata in scale and voluntariness [ESTABLISHED]: schema.org markup is optional and self-interested (sites want rich snippets); library metadata is mandated by cataloging standards; data repository metadata is required for deposit. The web's metadata is sparser but broader — billions of pages with basic markup versus millions of records with rich description [ESTABLISHED]. Search engines bridge the gap: they infer metadata from content, links, and user behavior, supplementing declared metadata with inferred metadata — a hybrid model that neither pure cataloging nor pure web publishing anticipated [EMERGING].

## 6. Formalization

### 6.1 Metadata and FAIR data principles

The FAIR principles (Findable, Accessible, Interoperable, Reusable) — now a global standard for research data — are fundamentally metadata requirements [ESTABLISHED]: **Findable** requires rich metadata registered in searchable catalogs; **Accessible** requires metadata to specify access protocols; **Interoperable** requires metadata to use formal, shared vocabularies; **Reusable** requires metadata to include provenance, licensing, and quality information [ESTABLISHED]. FAIR has become the dominant framework for research data governance, connecting metadata standards to open science policy [ESTABLISHED]. The limitation is that FAIR specifies what metadata should enable, not how to create it — the creation burden remains [EMERGING].

A metadata record can be formalized as a set of typed assertions:

$$M = \{(e_i, v_i, c_i, p_i)\}_{i=1}^{n}$$

where $e_i$ is an element (from schema $S$), $v_i$ is a value (literal or URI), $c_i$ is a confidence or quality score, and $p_i$ is provenance (who/what asserted it, when, from what source). In RDF terms, each assertion is a triple $(s, p, o)$ where $p$ is the property, $s$ is the resource, and $o$ is the value or related resource [ESTABLISHED]. Quality and provenance can be attached via reification or named graphs — the RDF model naturally supports this [ESTABLISHED].

## 7. Limitations and Open Problems

- **Burden vs. richness**: the more metadata required, the fewer resources get described — the completeness paradox [ESTABLISHED].
- **Schema proliferation**: hundreds of metadata schemas exist; choosing the right one and maintaining crosswalks is a persistent coordination problem [ESTABLISHED].
- **Semantic drift**: schema elements evolve; old records become inconsistent with new schemas — versioning is an unsolved problem at scale [EMERGING].
- **Provenance at scale**: tracking provenance for AI-generated content and automated metadata is technically feasible but institutionally immature [EMERGING].
- **Rights metadata for AI**: as AI systems consume metadata-rich corpora for training, rights metadata becomes both more valuable and more contested — who owns derived metadata? [CONTESTED].

## 8. Conclusion / Synthesis

Metadata is the invisible architecture of information organization: the schemas, elements, and vocabularies that make resources discoverable, preservable, and accountable. The typology — descriptive, structural, administrative, technical, preservation, rights, provenance — maps onto the lifecycle of information from creation to preservation. Schemas are the contracts; crosswalks are the bridges; registries are the governance. The field's central challenge is scaling: metadata creation must become cheaper, more automated, and more trustworthy without losing the human judgment that makes metadata meaningful. The convergence of library metadata standards (MARC, BIBFRAME, RDA) with web standards (schema.org, Dublin Core, PROV) and data standards (DCAT, DataCite) suggests a unified metadata future — but the coordination cost is substantial and the governance questions are largely unresolved.

### 8.1 Metadata as infrastructure

The deepest lesson of metadata theory is that metadata is infrastructure — invisible when it works, catastrophic when it fails [ESTABLISHED]. A library without metadata is a warehouse; a dataset without metadata is a pile of files; a web without metadata is unsearchable noise [ESTABLISHED]. The investment in metadata schemas, vocabularies, and governance is the investment in future discoverability — a form of information capital that compounds over time [ESTABLISHED]. As AI systems consume increasingly structured data, the quality of that metadata determines the quality of what machines can learn from it [EMERGING]. Metadata is not overhead; it is the foundation.

## Cross-References

- Chapter 71 (KOS Foundations; AIIS-15-071) — classification numbers and subject headings are metadata values; the KOS provides the vocabulary.
- Chapter 72 (Controlled Vocabularies; AIIS-15-072) — vocabularies constrain metadata values; SKOS represents vocabularies in RDF.
- Chapter 74 (Cataloging and Bibliographic Description; AIIS-15-074) — cataloging rules operationalize descriptive metadata creation.
- Chapter 75 (Semantic Web and Linked Data; AIIS-15-075) — RDF, schema.org, and linked data are the technical substrate for modern metadata.
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — knowledge graphs are metadata at instance scale.
- Chapter 61 (Data Foundations; AIIS-13-061) — data lineage and provenance connect to preservation metadata.
- Chapter 63 (Data Preparation and Integration; AIIS-13-063) — entity resolution and schema mapping are metadata interoperability problems.
- Chapter 17 (Databases; division 17) — data catalogs and metadata registries are database infrastructure.
- Chapter 22 (AI Ethics and Governance; division 22) — rights metadata and AI training data governance.

## References / Further Reading

- DCMI. (2020). *DCMI Metadata Terms*. Dublin Core Metadata Initiative.
- Library of Congress. (2021). *BIBFRAME: An Introduction*. LC Network Development and MARC Standards Office.
- PREMIS Editorial Committee. (2015). *PREMIS Data Dictionary for Preservation Metadata* (3rd ed.). Library of Congress.
- Library of Congress. (2022). *METS: Metadata Encoding and Transmission Standard*. LC Network Development and MARC Standards Office.
- W3C. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.
- Riley, J. (2010). *Understanding Metadata*. National Information Standards Organization.
- Hillmann, D. I., & Dussin, A. (2009). Improving the quality of metadata: A metadata research perspective. *Proceedings of the Dublin Core Conference*.
- Duval, E., Hodgins, W., Sutton, S. A., & Weibel, S. L. (2002). Metadata principles and practicalities. *D-Lib Magazine*, 8(4).
- Greenberg, J. (2003). Metadata quality: A user perspective. *Journal of the American Society for Information Science and Technology*, 54(4), 281–293.
- Gilliland, A. J. (2008). *Completing the Digital Picture: Metadata Management and Preservation*. ALA Editions.
- Zeng, M. L., & Qin, J. (2004). *Metadata*. ALA Neal-Schuman.
- Lagoze, C., et al. (1996). The Warwick Framework: A container for diverse sets of metadata. *D-Lib Magazine*, 2(4).
