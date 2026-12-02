---
domain_id: AIIS-18-089
title: "Archives, Records Management, and Scientific Information Infrastructure"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [archives, records management, digital records, preservation, provenance, chain of custody, OAIS, scientific repositories, research data management, persistent identifiers, open science]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/18_KNOWLEDGE_MANAGEMENT_DIGITAL_LIBRARIES/CH089_ARCHIVES_RECORDS_SCIENTIFIC_INFO_INFRA.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Archives, Records Management, and Scientific Information Infrastructure

## Abstract

This chapter covers the preservation and access infrastructure that complements digital libraries: archives and records management (the systematic control of records throughout their lifecycle, from creation through disposition), the principles of archival science (provenance, original order, respect des fonds, appraisal, description), digital preservation challenges (format obsolescence, authenticity, integrity, chain of custody), and the scientific information infrastructure that supports research (data repositories, preprint servers, research information management systems, persistent identifiers, metadata standards, and the open-science movement). These systems ensure that knowledge — whether organizational records or scientific data — remains authentic, accessible, and trustworthy over time.

## Keywords

archives, records management, digital records, provenance, original order, appraisal, OAIS, preservation metadata, PREMIS, chain of custody, scientific repository, research data management, persistent identifier, open science, FAIR

## 1. Archives and Records Management

### 1.1 Definitions and Distinctions

**Archives** preserve records of enduring value — evidence of activities, decisions, and contexts — selected through appraisal [ESTABLISHED]. **Records management** is the systematic control of records throughout their lifecycle: creation, classification, storage, retrieval, retention, disposition (destruction or archival transfer) [ESTABLISHED]. Records include documents, emails, databases, images, videos, and any information created/received in the course of business [ESTABLISHED].

Archives differ from libraries: libraries collect published information resources organized by subject; archives preserve unpublished records organized by provenance (creator/context) [ESTABLISHED]. The distinction blurs in the digital era but the provenance principle remains fundamental [ESTABLISHED].

### 1.2 The Records Lifecycle

Records move through phases [ESTABLISHED]:

1. **Creation/capture:** records are created or received; metadata is captured at creation (critical for context).
2. **Classification:** records are organized by function, subject, or provenance; filing systems and taxonomies apply.
3. **Storage/maintenance:** records are kept in systems (EDRMS, ECM, DMS) with access controls and versioning.
4. **Retrieval/use:** records are accessed for business, legal, or historical purposes.
5. **Retention/disposition:** retention schedules determine how long records are kept; expired records are destroyed or transferred to archives.

### 1.3 Archival Principles

- **Provenance (respect des fonds):** records from the same creator/context are kept together, maintaining their original relationships [ESTABLISHED].
- **Original order:** records are maintained in the order created/used by the creator, preserving context [ESTABLISHED].
- **Respect for original:** archivists preserve records as received, not reorganized by subject [ESTABLISHED].
- **Appraisal:** archivists select which records have enduring value — based on evidential, informational, or research value; not everything is preserved [ESTABLISHED].
- **Description:** archives are described through finding aids (inventories, guides, indexes) enabling discovery while respecting provenance [ESTABLISHED].

## 2. Digital Records and Preservation

### 2.1 Digital Record Challenges

Digital records differ from paper: they depend on software/hardware for interpretation, can be altered without trace, exist in vast volumes, and may lack clear creators or dates [ESTABLISHED]. Email, databases, social media, and born-digital documents create preservation challenges unknown to paper archives [ESTABLISHED].

### 2.2 Authenticity, Integrity, and Chain of Custody

- **Authenticity:** records are what they claim to be, created by whom they claim, when they claim [ESTABLISHED]. Digital authenticity requires metadata (creator, timestamp, signature) and trust infrastructure.
- **Integrity:** records haven't been altered; verified via checksums, digital signatures, and audit trails [ESTABLISHED].
- **Chain of custody:** documented history of who handled records, when, and why — critical for legal admissibility and trust [ESTABLISHED].
- **Preservation metadata:** PREMIS standard captures preservation actions, agents, and events; fixity checks detect alteration [ESTABLISHED].

### 2.3 Preservation Strategies

- **Migration:** converting records to current formats; preserves content but may lose functionality [ESTABLISHED].
- **Emulation:** recreating original software/hardware environment; preserves functionality but complex and expensive [ESTABLISHED].
- **Normalization:** converting to preservation-friendly formats (PDF/A, TIFF, open formats) at ingestion [ESTABLISHED].
- **Bit-level preservation:** storing exact bitstreams with checksums; necessary but insufficient without format/context preservation [ESTABLISHED].

### 2.4 OAIS Reference Model

The **Open Archival Information System (OAIS)** reference model (ISO 14721) defines a framework for long-term preservation: **ingest** (receive and validate), **archival storage** (preserve with fixity), **data management** (maintain metadata), **administration** (policies), **dissemination** (provide access), and **preservation planning** (monitor formats, plan migrations) [ESTABLISHED]. Trusted digital repositories seek certification under ISO 16363 [ESTABLISHED].

## 3. Scientific Information Infrastructure

### 3.1 The Scientific Data Lifecycle

Scientific knowledge flows through infrastructure: research → data creation → data management → publication → preservation → reuse [ESTABLISHED]. Each stage has infrastructure: lab notebooks, data management plans, repositories, journals, archives, and discovery services [ESTABLISHED].

### 3.2 Research Data Management

**Research data** includes raw data, processed data, code, protocols, and metadata needed to reproduce and validate research [ESTABLISHED]. **Research data management (RDM)** encompasses planning (data management plans), organization (standards, ontologies), storage (repositories), documentation (metadata, READMEs), sharing (repositories, journals), and preservation [ESTABLISHED]. Funders increasingly mandate data sharing and management plans [ESTABLISHED].

### 3.3 Scientific Repositories

- **Data repositories:** discipline-specific (GenBank for sequences, PDB for protein structures, ICPSR for social science, Dryad, Figshare, Zenodo for general) or institutional [ESTABLISHED].
- **Literature repositories:** preprint servers (arXiv, bioRxiv, medRxiv, SSRN), institutional repositories, PubMed Central [ESTABLISHED].
- **Code/software repositories:** GitHub, GitLab, Zenodo (software DOIs), Software Heritage (source code archive) [ESTABLISHED].
- **Negative results and replication:** repositories for failed experiments and replication studies — increasingly recognized as valuable [EMERGING].

### 3.4 Persistent Identifiers

**Persistent identifiers (PIDs)** ensure stable references: DOIs for publications/data/software, ORCIDs for researchers, RORs for organizations, ISNIs for contributors [ESTABLISHED]. PIDs enable citation, attribution, and long-term access; resolution infrastructure (doi.org, Handle system) provides indirection [ESTABLISHED]. PID adoption is incomplete; many resources lack persistent identification [ESTABLISHED].

### 3.5 Metadata Standards for Science

Domain-specific metadata schemas: Darwin Core (biodiversity), ISO 19115 (geospatial), DataCite (general research data), DDI (social science), schema.org extensions [ESTABLISHED]. Cross-domain interoperability uses mappings and ontologies; the variety of standards creates integration challenges [ESTABLISHED].

### 3.6 Open Science

**Open science** encompasses open access to publications, open data, open code, open peer review, and open methodologies [ESTABLISHED]. Drivers: reproducibility crisis, funder mandates, equity of access, and public funding accountability [ESTABLISHED]. Barriers: cost (APCs, infrastructure), privacy/ethics (sensitive data), IP concerns, and incentive misalignment (researchers gain little credit for data sharing) [ESTABLISHED]. The **FAIR principles** — Findable, Accessible, Interoperable, Reusable — provide a framework for data stewardship [ESTABLISHED]. Implementation of FAIR is uneven; "FAIR enough" vs. strict compliance is debated [CONTESTED].

## 4. Trust, Verification, and Integrity

Scientific and archival infrastructure must ensure trust: peer review, replication, provenance tracking, and integrity verification [ESTABLISHED]. Emerging approaches: blockchain for provenance (limited adoption), cryptographic signatures for data authenticity, and automated integrity checking [EMERGING]. The credibility of scientific knowledge depends on the trustworthiness of its infrastructure — a vulnerability when infrastructure fails or is compromised [ESTABLISHED].

## 5. AI and the Future of Archives

AI transforms archives and scientific infrastructure: automated description and metadata generation, semantic search over collections, entity extraction from historical documents, and AI-assisted appraisal [EMERGING]. Risks: AI-generated metadata may be inaccurate; AI may enable mass surveillance of archives; AI may accelerate obsolescence of preservation formats [EMERGING]. Opportunities: AI can make archives more accessible, discoverable, and usable — democratizing access to cultural and scientific heritage [HYPOTHESIS].

## 6. Archival Description and Access

### 6.1 Description Standards

Archives are described through hierarchical finding aids: collection-level descriptions (scope, content, dates, creator), series (file units grouped by function/activity), and item-level descriptions for significant materials [ESTABLISHED]. Standards: ISAD(G) (General International Standard Archival Description), EAD (Encoded Archival Description — XML encoding for machine processing), EAC-CPF (authority records for creators), and RiC (Records in Contexts — the new conceptual model replacing ISAD/EAC) [ESTABLISHED]. Description balances detail against cost; item-level description for everything is infeasible at scale [ESTABLISHED].

### 6.2 Access and Reference Services

Archives provide access through: reading rooms (physical and digital), reference services (archivists answer research queries), digital surrogates (scanned documents online), and increasingly APIs and bulk data downloads [ESTABLISHED]. Access restrictions balance preservation, privacy, and rights: closed periods (e.g., 30-75-100 year rules), donor restrictions, classification, and privacy legislation [ESTABLISHED]. The "right to be forgotten" and GDPR create tension with archival permanence — archives must balance preservation mandates against individual privacy rights [CONTESTED].

### 6.3 Digital Archives in Practice

Major digital archives: Internet Archive (web, books, media — controversial copyright practices), national web archives (UK Web Archive, Bibliothèque nationale de France), institutional archives, and community archives (Documenting the Now, community-driven preservation) [ESTABLISHED]. Web archiving faces scale, format, and legal challenges; the Internet Archive's legal battles over controlled digital lending illustrate copyright tensions [CONTESTED].

## 7. Scientific Information Infrastructure in Practice

### 7.1 The Research Lifecycle Infrastructure

Modern research depends on interconnected infrastructure [ESTABLISHED]:

- **Proposal/funding:** grant systems, institutional review boards.
- **Research:** lab notebooks (electronic), instruments, collaboration tools.
- **Data:** repositories, data management plans, standards.
- **Publication:** journals, preprints, peer review platforms.
- **Dissemination:** conferences, repositories, social media.
- **Preservation:** archives, trusted repositories, PID infrastructure.
- **Reuse:** discovery services, APIs, semantic web.

Each stage has standards and infrastructure; integration across stages remains incomplete [ESTABLISHED].

### 7.2 FAIR Implementation

FAIR principles (Findable, Accessible, Interoperable, Reusable) are aspirational; practical implementation varies [ESTABLISHED]. Findable: rich metadata, PIDs, indexing in aggregators. Accessible: standard protocols (HTTP, APIs), clear access conditions. Interoperable: standard formats, vocabularies, ontologies. Reusable: clear licenses, provenance, quality indicators [ESTABLISHED]. Tools like FAIRshake, FAIR Evaluator, and Data Stewardship Wizard assess compliance; certification is emerging [EMERGING].

### 7.3 Emerging Infrastructure

- **EOSC (European Open Science Cloud):** federated research infrastructure across Europe.
- **National initiatives:** NIH STRIDES, UK Research and Innovation infrastructure.
- **Domain repositories:** expanding coverage but uneven quality.
- **AI-ready infrastructure:** making scientific data machine-actionable for AI — a current frontier [EMERGING].

## 8. Records Management in Practice and Compliance

### 8.1 Records Management Programs

Effective records management requires [ESTABLISHED]:

- **Records inventory:** knowing what records exist, where, and their status.
- **Classification scheme:** organizing records by function/activity (not just subject).
- **Retention schedule:** specifying how long each record type is kept and its final disposition.
- **Storage systems:** EDRMS (Electronic Document and Records Management Systems), ECM, DMS.
- **Access controls:** permissions, classification levels, audit trails.
- **Disposition:** authorized destruction or archival transfer per schedule.
- **Training and compliance:** ensuring staff follow procedures.

Records management is both a compliance requirement (legal, regulatory) and an operational necessity (finding information, reducing storage costs, managing risk) [ESTABLISHED].

### 8.2 Legal and Regulatory Drivers

Records requirements come from: statutes (records retention laws), regulations (industry-specific: HIPAA for health, SOX for finance, GDPR for personal data), litigation (e-discovery requirements), and organizational policy [ESTABLISHED]. Non-compliance risks: legal penalties, loss of evidence, reputational damage [ESTABLISHED]. E-discovery — the process of identifying, preserving, and producing electronically stored information for litigation — is a major records management function [ESTABLISHED].

### 8.3 Personal Records and Privacy

Modern records include personal data: emails, social media, wearable data, location traces [ESTABLISHED]. Privacy regulations (GDPR right to erasure, CCPA) conflict with records retention requirements — organizations must balance legal obligations against individual rights [CONTESTED]. Data minimization (collect only what's needed) and purpose limitation (use only for stated purpose) are privacy-by-design principles [ESTABLISHED].

### 8.4 Digital Preservation Technologies

Preservation technologies [ESTABLISHED]:

- **Format registries:** documenting file formats, their dependencies, and preservation strategies (PRONOM, LoC format descriptions).
- **Migration tools:** converting to preservation formats (e.g., to PDF/A, TIFF, open formats).
- **Emulation environments:** recreating original software/hardware (EaaSI, Emulation-as-a-Service).
- **Fixity checking:** checksums to detect alteration (SHA-256, MD5).
- **Storage redundancy:** multiple copies, geographic distribution.
- **Disaster recovery:** backup, restore testing, business continuity planning.

Preservation is resource-intensive and perpetual; organizations must commit to long-term funding [ESTABLISHED].

## 9. Archival Theory and Historical Context

### 9.1 The Development of Archival Science

Archival science emerged from the need to manage the explosion of administrative records in modern states and organizations [HISTORICAL]. Key developments: the Dutch Manual (1898) establishing provenance and original order principles; the French tradition emphasizing respect des fonds; the American tradition emphasizing records management and appraisal [HISTORICAL]. Archival theory evolved from practical record-keeping to a discipline with theoretical foundations in the 20th century [HISTORICAL].

### 9.2 Core Archival Concepts

- **Provenance:** records from the same creator/context stay together — maintains evidential value.
- **Original order:** records maintained in the order created/used — preserves context.
- **Respect des fonds:** don't mix records from different creators — preserves integrity.
- **Appraisal:** archivists select what has enduring value — not everything is preserved.
- **Respect for original:** preserve records as received — don't reorganize.
- **Chain of custody:** documented history of handling — ensures authenticity.

These principles distinguish archives from libraries: archives preserve evidence of activities; libraries collect published information [ESTABLISHED].

### 9.3 Digital Archival Challenges

Digital records differ fundamentally from paper [ESTABLISHED]: they depend on software/hardware, can be altered without trace, exist in vast volumes, may lack clear creators/dates, and include formats unknown to paper archives (databases, emails, social media, born-digital documents) [ESTABLISHED]. Digital archival theory is still developing — the field is adapting traditional principles to new media while recognizing fundamental differences [ESTABLISHED].

### 9.4 Records vs. Archives

The distinction blurs in the digital era: records management (lifecycle control) and archival preservation (long-term access) are converging [ESTABLISHED]. Modern systems combine: records management for active records, archival preservation for historical records, and digital preservation throughout [ESTABLISHED]. The "records continuum" model (Upward) conceptualizes records as flowing through multiple dimensions rather than discrete stages [ESTABLISHED].

## 10. Interoperability in Archives and Scientific Infrastructure

### 10.1 Metadata Interoperability

Archives and repositories exchange metadata through: EAD/EAC (archival), Dublin Core (general), DataCite (research data), domain standards (Darwin Core, DDI), and crosswalks between schemas [ESTABLISHED]. The challenge is semantic: different communities use different terms for the same concepts; achieving semantic interoperability requires shared ontologies and community agreement [ESTABLISHED].

### 10.2 Protocols and APIs

- **OAI-PMH:** metadata harvesting for aggregation.
- **ResourceSync:** resource synchronization for preservation.
- **SRU/SRW:** search/retrieve protocol.
- **Content negotiation:** Linked Data access.
- **REST APIs:** custom access for modern applications.
- **SPARQL:** querying RDF data.

Standards enable federation but implementation varies; not all repositories fully comply [ESTABLISHED].

### 10.3 Persistent Identifier Infrastructure

PIDs require supporting infrastructure: registration agencies (CrossRef, DataCite), resolution services (doi.org, Handle), metadata services, and governance [ESTABLISHED]. PID adoption is incomplete; many resources lack persistent identification, risking link rot and citation failure [ESTABLISHED]. The Handle system and DOI are the dominant infrastructures; ARKs, URNs, and other schemes serve niche needs [ESTABLISHED].

## 11. Case Studies: Archives and Scientific Infrastructure

### 11.1 National Archives

National archives (US National Archives, UK National Archives) preserve government records: presidential papers, census data, military records, legal documents [ESTABLISHED]. They balance access (transparency, research) with restrictions (classification, privacy, ongoing investigations) [ESTABLISHED]. Declassification processes gradually open records; FOIA requests provide access pathways [ESTABLISHED].

### 11.2 Corporate Archives

Corporations maintain archives for: legal compliance (litigation, regulatory), institutional memory (history, heritage), and knowledge preservation (engineering, product development) [ESTABLISHED]. Challenges: business pressure to delete records, format obsolescence, and demonstrating value to justify preservation costs [ESTABLISHED].

### 11.3 Scientific Data Archives

Scientific archives preserve research data: GenBank (sequences), PDB (protein structures), ICPSR (social science), NASA data archives [ESTABLISHED]. They ensure reproducibility, enable reuse, and preserve scientific heritage [ESTABLISHED]. Challenges: data volume, format diversity, metadata completeness, and funding sustainability [ESTABLISHED].

## 12. Emerging Technologies and Future Directions

### 12.1 AI in Archives

AI transforms archival work: automated description generation, entity extraction from historical documents, semantic search over collections, and AI-assisted appraisal [EMERGING]. Risks: AI-generated metadata may be inaccurate; AI may enable mass surveillance of archives; AI may accelerate obsolescence of preservation formats [EMERGING]. Opportunities: AI can make archives more accessible and discoverable, democratizing access to cultural and scientific heritage [HYPOTHESIS].

### 12.2 Blockchain and Distributed Preservation

Blockchain has been proposed for provenance and integrity verification in archives [EMERGING]. Actual adoption is limited; the technology adds complexity without clear benefits over traditional cryptographic signatures and audit trails [CONTESTED]. Distributed preservation (LOCKSS, CLOCKSS) uses replication rather than blockchain for redundancy [ESTABLISHED].

### 12.3 Quantum and Future Preservation

Long-term preservation faces technological uncertainty: current storage media have limited lifespans; future technologies (quantum computing, new storage media) may render current approaches obsolete [EMERGING]. Preservation strategies must be format-agnostic and migration-ready to survive technological change [ESTABLISHED].

## 13. A Worked Example: A Preservation Workflow for Born-Digital Research Data

Sections 6–12 described archival description, records practice, and interoperability; this section instantiates them: a university research data repository committing to preserve a longitudinal public-health cohort study's born-digital data for 25 years [ESTABLISHED].

### 13.1 The material and its hazards

The dataset is heterogeneous: ~4 TB of survey data (CSV and proprietary statistical-software formats), ~600 GB of accelerometer time-series (proprietary binary), interview audio (WAV, plus a transcription vendor's proprietary format), scanned consent forms (PDF/A and uncompressed TIFF), and the analysis code (R and Python scripts with pinned-but-aging package dependencies) [ESTABLISHED]. Hazards are concrete: the statistical-software format's vendor has announced end-of-support; the transcription format is undocumented; consent forms include wet-ink signatures digitized inconsistently; and the analysis code depends on package versions that will not install in a decade [ESTABLISHED].

### 13.2 Appraisal and the preservation plan

Appraisal (§1's selection function) decides what is preserved at what level: the survey microdata and code are preservation-grade (full fidelity, format migration committed); audio is preserved as WAV masters with derived MP3 access copies; consent forms are preserved as high-resolution TIFF masters because they are legal evidence, with PDF/A derivatives for access; the proprietary statistical-software files are preserved *and* normalized — every file converted to CSV/Parquet with a documented crosswalk, because preserving a file you cannot open in 2040 is preserving a mystery, not data [ESTABLISHED].

The plan assigns each object a preservation tier matching §5's logic: bit-level preservation for everything (fixity checks, three geographically distributed copies — the 3-2-1 rule made literal), format migration for at-risk formats on a watchlist schedule, and emulation reserved for the small set of interactive artifacts (e.g., a legacy dashboard) where migration is impossible [ESTABLISHED].

### 13.3 Description, context, and the archival bond

Description follows the §6 practice: each dataset receives a formal catalog record with provenance (who collected it, under what consent, with what instruments), contextual documentation (codebooks, interview protocols, the grant proposals describing intended use), and relationships (which publications derive from which waves) [ESTABLISHED]. The critical insight of archival description — that context is part of the record — drives a specific decision: the *consent forms and protocols* are preserved alongside the data because data without its consent context is ethically unusable for secondary research, and future data users will need to know what participants agreed to [ESTABLISHED].

Fixity and integrity checking run on schedule: SHA-256 manifests verified quarterly against all three copies, with repair procedures tested annually — an untested restore is a rumor, not a capability [ESTABLISHED].

### 13.4 Access, ethics, and the controlled-data problem

Not all preserved data is openly accessible: health cohort microdata carries re-identification risk, so the repository implements a tiered access model — public metadata and documentation for everyone, de-identified extracts via application and data-use agreement, and restricted raw data accessible only through a controlled environment [ESTABLISHED]. This is the §4 trust-and-privacy argument made operational: preservation without access policy just creates a liability, and access without preservation ethics creates a breach waiting to happen [ESTABLISHED].

### 13.5 The long game

The workflow's hardest requirement is institutional, not technical: preservation commitments must survive the careers of the staff who made them. The repository therefore encodes its obligations in a formal preservation policy with funding escrow, succession documentation (a new curator can run the workflow from the runbooks alone), and periodic format-obsolescence reviews tied to the technology watchlist — the §12 emerging-technologies discussion inverted: the workflow's job is to notice when the future threatens the past [ESTABLISHED]. Chapter 90's lifecycle synthesis treats this repository as one node in the knowledge lifecycle; this example shows what "preservation" concretely costs and requires [ESTABLISHED].

### 13.6 Stress-testing the workflow: the audit and the decade drill

A preservation program is verified the way Chapter 102 verifies models: by adversarially probing its claims. The annual **restore drill** does not merely test backups — it tests the *human* system: a curator who was not involved in ingest attempts to reconstruct a usable dataset from the documentation alone, within a time budget. Failures are instructive: missing codebooks, undocumented column encodings, consent-form scans at insufficient resolution for re-identification checks — each becomes a workflow fix, and the drill's pass rate is itself a preservation metric reported to stakeholders [ESTABLISHED].

The **decade-scale risks** deserve explicit enumeration because they are where preservation programs actually fail. Format obsolescence is monitored (§12's watchlist), but the subtler risk is *semantic* obsolescence: the codebook that explains the data may survive while the *vocabulary* it references — a coding scheme, a diagnostic manual edition, a slang term in interview transcripts — quietly loses its referent; contextual documentation must therefore preserve not just data dictionaries but the reference works they depend on [ESTABLISHED]. Institutional succession is the largest risk of all: the repository's obligations are encoded in policy and runbooks precisely because the staff who designed the workflow will not be the staff who execute it in 2035; the preservation commitment is a property of the institution, not of its current employees [ESTABLISHED]. Finally, the workflow inherits §4's integrity argument at scale: fixity checking detects bit-rot but cannot detect *meaningful* corruption — a file that parses but whose values were silently transformed upstream; provenance documentation and cross-source validation (survey responses vs. accelerometer timestamps) are the semantic-integrity layer that bit-level checks cannot provide [EMERGING].

### 13.7 The workflow as a template: preservation readiness review

The example distills into a checklist any institution can apply to born-digital holdings. **Appraisal documented**: is there a written statement of what is preserved, at what fidelity, and why — or is preservation an accident of storage hoarding? **Format watchlist active**: are at-risk formats identified, monitored, and scheduled for migration before obsolescence, not after? **Fixity verified, restore tested**: are checksums checked on schedule *and* has an actual restore been demonstrated within the last year? **Context preserved**: do the records include the documentation — codebooks, protocols, consent context — that makes the data interpretable, or just the data itself? **Access policy explicit**: is it clear who may access what, under what conditions, and is that policy enforceable technically (tiered access) rather than aspirationally? **Succession documented**: could a new staff member run the workflow from the runbooks alone, and does the preservation commitment survive in policy and budget rather than in personal dedication? [ESTABLISHED].

Each item corresponds to a section of this chapter — appraisal (§1), preservation tiers (§2, §5), description and context (§6), access and trust (§4), interoperability (§10), and the institutional continuity that §12's emerging-technologies discussion implies — because archives and scientific infrastructure are ultimately *governance institutions* that happen to use technology, not technology institutions that happen to store data [ESTABLISHED]. The cohort-study example is deliberately demanding — 25-year horizon, heterogeneous formats, sensitive data, irreplaceable context — precisely because preservation systems that survive it will survive almost anything; the workflow's complexity is the honest price of the promise archives make [ESTABLISHED].

### 13.8 Numbers that anchor preservation planning

A few figures discipline preservation budgeting: the 3-2-1 rule (three copies, two media, one offsite) is the minimum viable redundancy, not a best practice [ESTABLISHED]; fixity checking on quarterly cycles catches bit-rot before it propagates to all copies; format watchlists should review at-risk formats annually because obsolescence arrives on vendor schedules, not institutional ones; and restore drills should be annual minimum because an untested backup is a hypothesis, not a capability [ESTABLISHED]. Cost scales roughly linearly with data volume for storage but super-linearly with heterogeneity — a homogeneous dataset of one format is cheap to preserve; the cohort study's five-format mix is typical of real research data and is where preservation budgets are actually spent [ESTABLISHED]. These heuristics transfer across the chapter's scope: records management (§1–2), scientific infrastructure (§3, §7), and the AI-era concerns of §5 all inherit the same preservation economics — the difference is only in what must be preserved and for how long [ESTABLISHED].

## 14. Limitations and Open Problems

1. **Born-digital volume:** exponential growth of digital records exceeds preservation capacity [ESTABLISHED].
2. **Format obsolescence:** software dependencies create preservation risk; migration costs are high [ESTABLISHED].
3. **Appraisal at scale:** selecting what to preserve from massive digital streams is unsolved [EMERGING].
4. **FAIR implementation:** principles are aspirational; practical compliance varies [CONTESTED].
5. **Interoperability:** metadata standards proliferate; cross-domain integration remains hard [ESTABLISHED].
6. **Sustainability:** preservation requires perpetual funding; business models are fragile [ESTABLISHED].
7. **AI challenges:** AI may both solve and worsen preservation problems [EMERGING].

## 15. Conclusion and Synthesis

Archives and records management preserve the evidence of activities; scientific information infrastructure preserves and shares research knowledge. Both face the fundamental challenge of digital preservation: ensuring that knowledge remains authentic, accessible, and meaningful over time despite technological change. The OAIS model, persistent identifiers, metadata standards, and FAIR principles provide frameworks; implementation remains uneven. These systems are the preservation layer beneath digital libraries (Chapter 88) and knowledge management (Chapters 86–87), completing the information lifecycle addressed in Chapter 90 (AIIS-18-090).

## Cross-References

- Chapter 86 (KM Foundations; AIIS-18-086) — organizational knowledge context
- Chapter 87 (KM Systems and Knowledge Engineering; AIIS-18-087) — technical KM infrastructure
- Chapter 88 (Digital Libraries; AIIS-18-088) — library collections and access
- Chapter 90 (Knowledge Lifecycle; AIIS-18-090) — lifecycle synthesis
- Chapter 15's domain (Information Organization; AIIS-15-*) — classification and metadata
- Chapter 13's domain (Data Science; AIIS-13-*) — research data lifecycle
- Division 22 (AI Ethics, Law, Governance; AIIS-22-*) — legal/regulatory frameworks for records

## References / Further Reading

- Duranti, L. (1998). *Diplomatics: New Uses for an Old Science*. Scarecrow Press.
- Bearman, D. (1994). *Electronic Evidence: Transferability and Other Foundational Aspects of Strategic Approaches to the Preservation of Electronic Records*. Mellon Foundation.
- ISO 14721:2012 — *Space data and information transfer systems — Open archival information system (OAIS) — Reference model*.
- PREMIS Data Dictionary for Preservation Metadata (Library of Congress).
- ISO 16363:2012 — *Audit and certification of trustworthy digital repositories*.
- Dollar, C. M., & Kim, H. W. (2008). *Provenance: A Critical History of Archival Ideas*. Scarecrow Press.
- Millar, L. S. (2010). *Archives: Principles and Practices*. Neal-Schuman.
- Cox, R. J. (2001). *Managing Information for the Future: Disposal and Deletion of Records*. Glenbridge.
- Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018.
- Force11 Joint Declaration of Data Citation Principles.
- CODATA/Research Data Alliance outputs on data policies.
- Software Heritage archive (softwareheritage.org).
