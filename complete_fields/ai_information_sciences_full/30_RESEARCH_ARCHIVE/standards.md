---
domain_id: AIIS-30-STANDARDS
title: Standards and Frameworks Registry
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [standards, protocols, W3C, ISO, NIST, regulation]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/30_RESEARCH_ARCHIVE/standards.md
document_type: document
last_reviewed: 2026-11-29
---

# Standards and Frameworks Registry

Real, verifiable standards, protocols, and governance frameworks relevant to AI and Information Sciences. Status as of 2026-11. For fast-moving items (AI Act phased rollout, ISO/IEC revisions), verify against issuing body before citing dates.

## Semantic Web / Knowledge Representation (W3C)

| Name | Body | Purpose | Status |
|------|------|---------|--------|
| RDF 1.1 (Concepts, Semantics, Syntaxes, Schema) | W3C | Graph-based data model (subject-predicate-object triples) for web-scale knowledge representation | W3C Recommendation (2014) |
| RDFS 1.1 | W3C | Lightweight vocabulary language for RDF; classes, properties, subClassOf, domain/range | W3C Recommendation (2014) |
| OWL 2 | W3C | Ontology language with description-logic semantics; profiles EL/QL/RL for tractability | W3C Recommendation (2012) |
| SPARQL 1.1 | W3C | Query language and protocol for RDF graphs; includes update, federation, aggregates | W3C Recommendation (2013) |
| SKOS | W3C | Representation of thesauri, taxonomies, classification schemes in RDF | W3C Recommendation (2009) |
| PROV-O | W3C | Provenance ontology for describing entities, activities, agents in RDF | W3C Recommendation (2013) |
| SHACL | W3C | Constraint language for validating RDF graphs against shapes | W3C Recommendation (2017) |

## Web Structured Data

| Name | Body | Purpose | Status |
|------|------|---------|--------|
| schema.org | Schema.org community (Google, Microsoft, Yahoo, Yandex) | Shared vocabulary for structured web data (JSON-LD, microdata, RDFa); consumed by search engines for rich results | Living standard, ongoing |
| JSON-LD | W3C | JSON-based serialization of linked data; primary syntax for schema.org deployment | W3C Recommendation (2014, updated) |

## Library and Information Organization

| Name | Body | Purpose | Status |
|------|------|---------|--------|
| MARC21 | Library of Congress / MARC Standards Office | Bibliographic record format for library catalogs and exchange | Ongoing standard |
| RDA | RDA Toolkit / ALA, CDNL, BSI | Cataloging standard implementing FRBR entities (Work/Expression/Manifestation/Item) | Current standard (2010–) |
| FRBR / FRBRoo / LRMs | IFLA | Conceptual models for bibliographic and authority data | FRBR 1998; consolidated in IFLA LRM (2017) |
| ISBD | IFLA | International Standard Bibliographic Description — element order/ISBD punctuation | Ongoing |
| DDC | OCLC | Enumerative decimal classification | Ongoing; edition 23+ |
| LCC | Library of Congress | Enumerative classification for research libraries | Ongoing |
| UDC | UDC Consortium | Faceted derivative of Dewey for international documentation | Ongoing |
| ISO 25964 | ISO | Thesauri and interoperability with other vocabularies (parts 1–2) | Published (2011–2013) |
| ISO 21127 (CIDOC CRM) | ISO | Ontology for cultural heritage information integration | Published (2006, revised) |

## Preservation and Records

| Name | Body | Purpose | Status |
|------|------|---------|--------|
| OAIS (ISO 14721) | ISO / CCSDS | Reference model for long-term digital preservation systems | ISO standard (2012) |
| PREMIS | Library of Congress (maintained by community) | Preservation metadata (object, event, agent, rights) | Ongoing data dictionary |
| METS | Library of Congress | Metadata encoding and transmission for complex digital objects | Ongoing |
| IIIF | International Image Interoperability Framework community | APIs for interoperable image delivery and annotation | Living standard |

## AI Governance, Safety, and Risk

| Name | Body | Purpose | Status |
|------|------|---------|--------|
| NIST AI Risk Management Framework (AI RMF 1.0) | NIST (US) | Voluntary Govern–Map–Measure–Manage framework for AI risk | Published Jan 2023; Generative AI Profile 2024 |
| NIST AI 600-1 (Generative AI Profile) | NIST | Risk-management guidance specific to generative AI | Published 2024 |
| ISO/IEC 42001 | ISO/IEC | AI management system standard (certifiable) | Published Dec 2023 |
| ISO/IEC 23894 | ISO/IEC | Guidance on AI risk management | Published 2023 |
| ISO/IEC 5338 | ISO/IEC | AI system life cycle processes | Published 2023 |
| EU AI Act (Regulation (EU) 2024/1689) | European Parliament/Council | Risk-tiered legal obligations for AI systems placed on EU market | In force Aug 2024; phased application through 2026–2027 |
| GDPR | European Parliament/Council | Data protection regulation governing personal data processing | In force May 2018; directly constrains AI data practices |
| IEEE 7000 series | IEEE | Standards for ethical concerns in system design (7000), algorithmic bias (7010), data privacy (7002) | Mix of published/in-development |
| OECD AI Principles | OECD | Five value-based principles for trustworthy AI | Adopted 2019; adopted by ~50+ adherents |

## Notes

- "Living standard" = maintained by community, versioned informally (schema.org).
- EU AI Act obligations phase in: prohibitions Feb 2025, GPAI obligations Aug 2025, high-risk Aug 2026–2027.
- ISO/IEC 42001 is certifiable; AI RMF is voluntary guidance — complementary, not interchangeable.
- For compliance questions, always consult the issuing body; this registry is descriptive, not legal advice.
