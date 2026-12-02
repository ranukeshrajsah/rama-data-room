---
title: "DOMAIN 087 — MEDICAL INFORMATICS, HEALTH INFORMATION SYSTEMS AND DIGITAL MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_087/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
---
# DOMAIN 087 — MEDICAL INFORMATICS, HEALTH INFORMATION SYSTEMS AND DIGITAL MEDICINE

## Treatise — PART 005: DEEP DIVE III — HEALTH DATA STANDARDS AND INTEROPERABILITY PLUMBING

**Continuation of** `treatise_part001.md` (Chapters 0–13), `treatise_part002.md` (Chapters 14–24), `treatise_part003.md` (Chapters 25–26) and `treatise_part004.md` (Chapters 27–31). This installment engineers the interoperability layer in depth: the internal architecture of clinical terminologies and code systems, the message and document standards (HL7 v2, CDA, DICOM) that carry most production health data today, the FHIR implementation stack — resources, profiles, SMART authorization and operations — and the exchange infrastructure (interface engines, health information networks, identity resolution) that connects it all. Chapter numbering continues; these are reference-depth chapters for integration engineers, terminology specialists, interoperability architects and standards implementers.

---

## 32. CLINICAL TERMINOLOGIES — ENGINEERING INTERNALS

### 32.1 What a terminology actually is

Chapter 6 surveyed the clinical code systems at the policy level — SNOMED CT, LOINC, ICD, RxNorm and their purposes. This chapter examines their internal architecture, because terminology is where clinical meaning meets software engineering, and the engineering properties of each system determine what it can and cannot express.

A clinical terminology is, at minimum, a set of **concepts** — discrete units of meaning ("myocardial infarction," "hemoglobin A1c," "acetaminophen 500 mg tablet") — each with an identifier, one or more human-readable labels, and relationships to other concepts. The engineering richness comes from the relationships and the rules governing them:

- **Is-a (subsumption) hierarchies** — SNOMED CT's backbone: "acute myocardial infarction" is-a "myocardial infarction" is-a "ischemic heart disease" is-a "disease of cardiovascular system." Hierarchies enable aggregation (count all ischemic heart disease regardless of specificity) and reasoning (a rule about "cardiovascular disease" catches all descendants).
- **Attribute relationships** — SNOMED's description logic: concepts have defining attributes (site, morphology, finding site, associated morphology, causative agent). "Fracture of femur" = fracture + finding site = femur. Post-coordination combines concepts with attributes to express meanings not in the pre-coordinated content.
- **Synonymy** — multiple labels per concept ("heart attack," "MI," "myocardial infarction" all map to the same concept), essential for matching clinician-entered text to coded concepts.
- **Mappings** — cross-references to other code systems: SNOMED CT maps to ICD-10-CM for billing, to LOINC for lab tests, to RxNorm/CVX for drugs and vaccines.

The **release-file format** is the engineering substrate. SNOMED CT is distributed as RF2 (Release Format 2) files — concept files, description files, relationship files, refset (reference set) files — that implementations load into a terminology server or database. A full SNOMED CT release is hundreds of thousands of active concepts and millions of relationships; US editions add clinical-findings content; the "machine-readable" reality is gigabytes of structured data that must be versioned, loaded, queried and updated on a release cycle.

### 32.2 SNOMED CT internals

SNOMED CT is the most semantically rich clinical terminology and the most complex to implement. Its architecture:

**Concepts** have a concept ID (permanent, never reused), a Fully Specified Name (FSN — the unambiguous canonical name, e.g., "myocardial infarction (disorder)"), and status (active/inactive). Active concepts can be used; inactive concepts are retired but preserved for historical data.

**Descriptions** provide the human-readable surface: FSN, preferred term (the display term), and synonyms. The FSN's parenthetical qualifier ("(disorder)," "(finding)," "(procedure)") disambiguates homographs.

**Relationships** define semantics. **Is-a** relationships build the hierarchy (stated views organize concepts for browsing; inferred views compute all ancestors). **Attribute** relationships (finding site, morphology, causative agent, etc.) define post-coordinated expressions. **Other** relationships include mapping references.

**Reference sets (refsets)** are SNOMED's extension mechanism — curated subsets with additional attributes: the ICD-10-CM map refset, the LOINC map refset, clinical finding refsets (e.g., "all findings indicating sepsis"), and specialty refsets (oncology, pediatrics). Refsets are how implementations slice the terminology for specific purposes.

**Post-coordination** allows composing expressions from concepts + attributes + values (e.g., "fracture of left femur" = fracture + finding site = femur + laterality = left). Post-coordinated expressions require an **expression parser** and **normal form** (SNOMED's canonical representation) for storage and comparison. This is where terminology meets software engineering most deeply: an EHR storing a post-coordinated expression must decide whether to store the compositional expression (richer, harder to query) or pre-coordinate to a single concept (simpler, lossy). Most production systems use pre-coordinated content for routine documentation and post-coordination for specialized domains (oncology TNM staging, dental findings).

**Mapping to ICD-10-CM** is the billing-critical mapping. SNOMED→ICD-10-CM is a **map refset** with multiple targets per concept, marked by map advice ("ALWAYS," "WHENEVER POSSIBLE," "NEVER"). The mapping is many-to-many: one SNOMED concept can map to multiple ICD codes depending on encounter context (inpatient vs. outpatient, principal vs. secondary diagnosis), and one ICD code maps to many SNOMED concepts. The mapping is maintained by NLM and is lossy in both directions — ICD-10-CM has billing-specific distinctions (7th characters, laterality, encounter type) that SNOMED doesn't capture, and SNOMED has clinical distinctions that ICD collapses.

### 32.3 LOINC internals

LOINC (Logical Observation Identifiers Names and Codes) covers laboratory tests, clinical observations and documents. Its architecture is **axis-based**: each LOINC code is defined by six axes — component (what is measured), property (the attribute measured, e.g., mass concentration vs. catalytic concentration), time (point in time vs. 24-hour urine), system (specimen or body site), scale (quantitative vs. ordinal vs. narrative), and method (if relevant). The axes produce names like "Hemoglobin [Mass/volume] in Blood" or "Glucose [Moles/volume] in Serum."

The axis model is LOINC's strength and weakness. Strength: it forces precision — "glucose" isn't a LOINC code; "glucose in serum, quantitative" is, and it's distinct from "glucose in blood, quantitative" or "glucose in urine." Weakness: the axes can produce combinatorial ambiguity (the same test described differently), and LOINC codes require mapping from local laboratory test codes — a continuous informatics function because laboratories add tests, change methods (changing the method axis changes the code) and send-out tests.

**LOINC for documents** (LOINC codes for clinical documents — progress notes, discharge summaries, operative reports) enables document-type identification in interoperability. **LOINC answer lists** provide coded values for ordinal observations (e.g., urine dipstick results: negative, trace, 1+, 2+, 3+).

The **RELMA** (Registry and Mapping) tool is LOINC's terminology server — a web-accessible mapping service for LOINC and SNOMED CT that supports mapping requests and answer lists. Implementations also use terminology servers like Apelon, IMO, or open-source CTS2 servers.

### 32.4 ICD-10-CM, ICD-11, RxNorm, NDC, CVX, CPT/HCPCS and UCUM

The remaining code systems have different architectures suited to different purposes:

**ICD-10-CM** (International Classification of Diseases, 10th Revision, Clinical Modification) is a **classification** — a statistical/billing artifact, not a terminology. Its hierarchy is a rubric: chapters → blocks → categories → subcategories, with laterality, encounter type (initial/subsequent/sequela), and severity/complexity captured in the code structure (3–7 characters). ICD-10-CM is designed for morbidity classification and billing, not clinical care; its clinical limitations (no post-coordination, limited clinical detail, billing-driven distinctions) are why SNOMED CT exists for clinical documentation. **ICD-11** (WHO, effective January 2022 for mortality; morbidity adoption varies) moves toward a more modern foundation-layer model with post-coordination support and better clinical detail, but US clinical/billing adoption remains ICD-10-CM-based.

**RxNorm** (NLM) normalizes drug names: it provides a normalized name and identifier (RXCUI) for every drug product concept, with relationships between ingredient, strength, dose form and brand/generic. RxNorm's **TTY (term type)** hierarchy — ingredient (IN), precise ingredient (PIN), dose form (DF), branded drug (SCD/SBD), clinical drug (SCD) — lets implementations reason at different levels: "acetaminophen" (ingredient) vs. "acetaminophen 500 mg oral tablet" (clinical drug) vs. "Tylenol 500 mg" (branded). RxNorm is the **interlingua** for medication interoperability: NDC codes (billing/product level) and local catalog codes map through RxNorm.

**NDC** (National Drug Code) is the billing-level product identifier — 11 digits identifying manufacturer, product and package size. NDC is a labeling standard, not a clinical terminology; one clinical drug (RxNorm) maps to many NDCs (different manufacturers, package sizes).

**CVX** (CDC Vaccine Code Set) identifies vaccines for immunization registries — a compact code set (MVX manufacturer codes + CVX vaccine codes) that immunization information systems use.

**CPT** (Current Procedural Terminology, AMA) and **HCPCS** (Healthcare Common Procedure Coding System, CMS) are procedure/service code sets for billing. CPT is licensed (AMA copyright) — a significant implementation cost — and HCPCS Level II covers supplies, DME and non-physician services. CPT/HCPCS codes carry no clinical semantics; they're billing identifiers that map to clinical concepts through local documentation.

**UCUM** (Unified Code for Units of Measure, Regenstrief) provides unambiguous unit codes for quantitative results — "mg/dL," "mmol/L," "IU/L" — solving the unit-ambiguity problem that plagues lab result exchange ("5.2" means different things in different units). UCUM is increasingly required in FHIR-based exchanges where UCUM codes populate the `valueQuantity.code` field.

### 32.5 Terminology services and mapping engineering

A **terminology service** is the software layer that loads, stores, queries and manages code systems. Functions: concept lookup (code → preferred term + synonyms), subsumption queries (find all descendants of "diabetes mellitus"), crosswalk queries (SNOMED → ICD-10-CM), expression parsing (post-coordinated SNOMED), and release management (versioning, update deployment). Commercial terminology servers (Apelon, IMO HealthInfo, Merative/Multum) and open-source options (Snowstorm/TSL for SNOMED, OHDSI Athena for OMOP) implement these functions; FHIR's terminology services define RESTful APIs for the same operations (`$lookup`, `$validate-code`, `$subsumes`, `$expand`).

**Mapping** — the translation between code systems — is the engineering bottleneck of semantic interoperability. Clinical data uses local codes, vendor-specific codes, or different national code sets in different contexts: a US EHR uses ICD-10-CM for billing, SNOMED for clinical documentation, RxNorm for drugs; a European system uses ICD-10 (WHO), ATC for drugs, LOINC for labs. Mapping between these is lossy, many-to-many, and context-dependent. The engineering approaches:

- **Crosswalk tables** — explicit mappings maintained by standards bodies (SNOMED→ICD-10-CM refset, RxNorm→NDC mapping, WHO ICD-10↔ICD-11 map) or local mappings maintained by the organization. Crosswalks require continuous maintenance as code systems release updates.
- **Mapping engines** — software that applies crosswalks, handles many-to-many relationships, and manages mapping confidence/quality (e.g., the OHDSI Athena vocabulary, which maps OMOP concept IDs to source vocabularies).
- **Approximate/similarity mapping** — for local codes without explicit crosswalks, mapping by name similarity, hierarchy position or ML-based matching. This is error-prone and requires human validation; it is the mechanism behind most "we mapped the local lab codes" projects and the source of most mapping errors.
- **Post-coordination for unmapped concepts** — when no target code exists, composing an expression from component concepts. This preserves meaning but requires the receiving system to support post-coordination — which many don't.

The engineering reality: **semantic interoperability is never complete**. A SNOMED concept mapped to ICD-10-CM loses clinical detail; an ICD-10-CM code mapped back to SNOMED is ambiguous; a local lab code mapped to LOINC may be approximate; and clinical context (encounter type, severity, laterality) is frequently lost in translation. The data platforms of Chapter 15 manage this through concept-ID normalization (OMOP's approach — every source code maps to a standard concept ID) and through explicit vocabulary documentation; the exchange standards of Chapter 33 require code systems to be specified (`system` + `code`) precisely because bare codes are meaningless without their terminology context.

---







## 33. MESSAGING AND DOCUMENT STANDARDS — HL7 v2, CDA AND DICOM

### 33.1 HL7 v2: the production backbone

Chapter 6 described HL7 v2 at the standard level; here we examine the engineering. HL7 v2 is a **pipe-delimited text messaging standard** — messages are strings of segments separated by carriage returns, fields separated by pipes (`|`), components by carets (`^`), repetitions by tildes (`~`), and escape sequences for special characters. A typical ADT message:

```
MSH|^~\&|SendingApp|SendingFac|ReceivingApp|ReceivingFac|20240101120000||ADT^A01|MSG00001|P|2.5
EVN|A01|20240101115900
PID|1||MRN12345^^^Hospital^MR||Smith^John^M||19650312|M||W|123 Main St^^Anytown^ST^12345||(555)555-1234||en
PV1|1|I|ICU^101^1^Hospital^^^^^Y||||||||||||||||||||||||||||20240101115900
```

Each segment has a three-letter code (MSH = message header, EVN = event, PID = patient identification, PV1 = patient visit) followed by numbered fields. Field numbers are fixed by the standard; optional fields may be empty. The **message type** in MSH-9 (`ADT^A01` = admission notice) determines which segments are required and their structure. **Trigger events** (A01 = admit, A03 = discharge, A08 = update patient) define when messages are sent.

The engineering challenges of HL7 v2:

- **Encoding fragility** — the pipe-delimited format is simple but brittle: field values containing pipes, carets or the escape character must be escaped; a malformed message can corrupt downstream parsing. Most production interfaces use interface engines or middleware to parse and validate.
- **Optional fields and site-specific conventions** — the standard permits site-specific extensions (Z-segments, Z-fields) and optional-field usage varies by implementation; two "ADT^A01" messages from different systems may have different optional fields populated, requiring defensive parsing.
- **Version proliferation** — HL7 v2 has versions 2.1 through 2.8.2 with incremental changes; most production traffic is 2.3.1, 2.4 or 2.5; version negotiation is a real interoperability task.
- **No inherent semantics** — HL7 v2 messages carry codes (in OBX-3 for observations, OBR-4 for orders) but the codes' meaning depends on the code system referenced in OBX-3's third component (e.g., `GLU^Glucose^LN` where LN = LOINC). A message with an uncoded or locally-coded field is semantically ambiguous.

**HL7 v2 message flows** cover the core clinical workflow: **ADT** (admit/discharge/transfer — patient movement), **ORM/ORU** (orders and results — ORM^O01 order message, ORU^R01 observation result), **SIU** (scheduling), **MDM** (medical document management — sending notes/documents), **DFT** (financial transactions — charges), **RDE** (pharmacy — pharmacy orders and queries), and **QRY/ACK** (queries and acknowledgments). Each flow has specific segment structures, required fields and acknowledgment semantics.

**HL7 v2 acknowledgment (ACK)** is the reliability mechanism: the receiving system sends an ACK message indicating acceptance (AA), application error (AE), or rejection (AR); the sending system retries on AE/AR or timeout. ACK semantics are implementation-specific — some systems ACK receipt, others ACK successful processing — and ACK failures are a common interface-debugging problem.

**Site-specific implementation guides** — such as those from IHE (Integrating the Healthcare Enterprise), regional health information organizations, or national programs (e.g., Australia's NEHTA, Canada's CIHI) — constrain the optional fields and define required usage for specific workflows. These guides are where the standard becomes deployable.

### 33.2 CDA: structured clinical documents

**CDA (Clinical Document Architecture)** is HL7's XML-based document standard for clinical notes — progress notes, discharge summaries, operative reports, referral letters, and the **C-CDA (Consolidated CDA)** used in health information exchange. CDA documents have three levels:

- **Header** — document metadata: document type (LOINC code), author, custodian, patient, encounter, confidentiality code, effective time. The header makes the document self-describing.
- **Body** — the clinical content, structured as **sections** (each with a LOINC document-section code — "History of Present Illness," "Assessment and Plan," "Medications") containing **entries** (observations, procedures, medications, problems — each with coded data and optional narrative text).
- **Narrative block** — every section can carry an unstructured XHTML narrative for human readability, with machine-readable structured entries alongside.

The engineering significance: CDA documents carry **both** structured data (coded entries queryable by machines) and narrative text (readable by humans). The structured entries use the same code systems as other standards (LOINC for observations, SNOMED for problems, RxNorm for medications); the narrative preserves clinical nuance that structured entries lose.

**C-CDA** is the exchange profile: a specific CDA document type that consolidates a patient's record into sections (problems, medications, allergies, results, procedures, encounters, plan of care, social history, vital signs, immunizations). C-CDA is the primary document format for HIE exchange in the US — when a hospital queries an HIE for a patient's records, the response is typically C-CDAs. The engineering challenges: C-CDA is verbose XML (a single patient's consolidated record can be hundreds of kilobytes); the structured/narrative duality creates ambiguity (which is authoritative?); and C-CDA generation requires mapping local EHR data to the CDA structure — a significant interface-engineering project per source system.

### 33.3 DICOM: the imaging standard's plumbing

Chapter 12 surveyed PACS and DICOM at the architecture level; here we examine the protocol mechanics. **DICOM** (Digital Imaging and Communications in Medicine) is not a single protocol but a comprehensive standard covering: image format and metadata, network communication protocols, storage, printing, and workflow.

**The information object** is the core abstraction. Every DICOM object (image, structured report, presentation state, waveform) has two parts: **Pixel Data** (the actual image/signal) and **metadata** (tags describing the image — patient ID, study date, modality, acquisition parameters, laterality, body part). DICOM defines **Information Object Definitions (IODs)** — templates specifying which tags are required/optional for each object type. A CT image IOD requires patient ID, study instance UID, series instance UID, modality, and specific acquisition tags; an X-ray IOD differs.

**Unique Identifiers (UIDs)** are DICOM's identity mechanism: every study, series and instance has a globally unique UID (e.g., `1.2.840.113619.2.55.3.2831164358.704.1234567890.789`) that must be unique across all systems forever. UID management — generating, storing, reconciling — is a real engineering problem: duplicate UIDs across merged patient records cause image misattribution; UID-based queries are how PACS retrieves studies.

**Communication protocols**: **DIMSE** (DICOM Message Service Element) is the original networking protocol — C-FIND (query), C-MOVE/C-GET (retrieve), C-STORE (send), C-ECHO (verify) — used for modality-to-PACS and PACS-to-workstation communication. **DICOMweb** is the modern RESTful/HTTP-based protocol — QIDO-RS (query), WADO-RS (retrieve), STOW-RS (store), QIDO-RS/WADO-RS/STOW-RS — increasingly used for web-based viewers and cloud PACS. **HL7 v2** carries DICOM study-level metadata (ORM for orders, ORU for results) while DICOM carries the images themselves — the two standards interoperate through the RIS/PACS workflow.

**The metadata is where clinical meaning lives**: DICOM tags like `(0018,0050) Slice Thickness`, `(0028,0010) Rows`, `(0020,4000) Image Comments`, `(0040,A043) Concept Name Code Sequence` (for structured content in SR objects) carry the clinical and technical context. **Structured Reports (SR)** — DICOM objects containing coded clinical content (measurements, findings, CAD results) — are increasingly important for quantitative imaging and AI integration.

**The pixel data is where the image lives**: compressed formats (JPEG, JPEG 2000, JPEG-LS, RLE) reduce storage; **transfer syntaxes** specify encoding (uncompressed, compressed, encapsulated); **presentation states** store display parameters (window/level, annotations) separately from pixel data so the same image can be displayed differently. **Whole-slide imaging** (pathology) uses DICOM for histopathology — a growing domain.

**Vendor neutrality** is DICOM's promise and its practical limitation: DICOM-compliant devices can interoperate in principle, but vendor-specific extensions, inconsistent tag usage, and implementation quirks mean "DICOM compliant" doesn't guarantee seamless integration. The **IHE (Integrating the Healthcare Enterprise)** profiles — especially the radiology profiles (SWF - Scheduled Workflow, PIR - Patient Information Reconciliation, KOS - Key Image Note) — constrain DICOM usage for specific workflows and are what make multi-vendor radiology departments workable.

---

## 34. FHIR — IMPLEMENTATION ENGINEERING

### 34.1 The resource model

Chapter 7 described FHIR at the architectural level; here we examine the implementation. FHIR (Fast Healthcare Interoperability Resources) represents clinical data as **resources** — JSON or XML objects with a common structure: `resourceType` (e.g., `Patient`, `Observation`, `MedicationRequest`), `id` (logical id within the server), `meta` (version, lastUpdated, profile, security labels), and resource-specific fields. Resources link via **references** (`subject: {reference: "Patient/123"}`) rather than embedded data, enabling a graph structure.

The base specification defines ~150 resource types covering the full clinical spectrum: demographics (Patient, RelatedPerson), clinical (Condition, Observation, Procedure, MedicationRequest, AllergyIntolerance, Immunization), encounters (Encounter, EpisodeOfCare), documents (DocumentReference, Composition), orders (ServiceRequest, MedicationRequest, NutritionOrder), results (Observation, DiagnosticReport), care plans (CarePlan, CareTeam), devices (Device, DeviceMetric), financial (Coverage, Claim, ExplanationOfBenefit), and infrastructure (Bundle, OperationOutcome, CapabilityStatement).

**Profiles** constrain base resources for specific use cases: a profile adds required elements, value sets, extensions and invariants. **US Core** profiles (the US interoperability baseline) define the minimum required data for US clinical exchange — e.g., the US Core Patient profile requires `name`, `birthDate`, `gender`, `address`, `telecom`, `identifier`; the US Core Observation profile constrains which observations are required for specific use cases. Profiles are how FHIR achieves both flexibility (base resources are generic) and interoperability (profiles standardize usage).

**Extensions** add fields beyond the base resource — e.g., US Core extensions for race/ethnicity (using CDC race/ethnicity value sets), disability status, or implementation-specific data. Extensions are namespaced (`http://hl7.org/fhir/us/core/StructureDefinition/us-core-race`) and carry their own value sets and cardinality.

### 34.2 FHIR RESTful API and operations

FHIR defines a RESTful API: resources are accessed at endpoints (`GET /Patient/123`, `GET /Observation?patient=123&category=laboratory`), created with `POST`, updated with `PUT`/`PATCH`, and deleted with `DELETE`. **Search** uses query parameters (`?code=8867-4` for LOINC glucose, `?date=ge2024-01-01` for date ranges, `?_include` for included resources). **History** (`GET /Patient/123/_history`) returns all versions; **vread** (`GET /Patient/123/_history/5`) returns a specific version.

**Operations** are server-side functions invoked via `$` syntax: `$everything` (return all data for a patient — the compartment query), `$validate` (validate a resource against profiles), `$expand` (expand a ValueSet), `$lookup`/`$validate-code`/`$subsumes` (terminology operations), `$match` (patient matching), `$csv`/`$export` (bulk data export), `$graph` (data aggregation). **Batch** (`POST /` with a Bundle of requests) and **transaction** (atomic multi-resource operations) support bulk operations.

**Bundles** are the container for collections of resources — search results, transaction payloads, document contents. A Bundle has `type` (searchset, transaction, document, collection, message) and `entry` elements each containing a resource and optional request metadata (method, URL, if-match for versioning).

### 34.3 Subscriptions and event-driven exchange

**FHIR Subscriptions** enable event-driven notification: a client subscribes to resource changes (`Subscription` resource with criteria like `Observation?patient=123`), and the server sends notifications (REST hook, WebSocket, email, or messaging) when matching resources change. Subscription channels include `rest-hook` (HTTP POST to a client endpoint), `websocket` (persistent connection), `email`, and `message` (FHIR messaging). Subscriptions are the mechanism for real-time alerts, CDS Hooks integration, and event-driven workflows — replacing polling with push.

**CDS Hooks** is the CDS integration standard: a CDS service exposes `discovery` (what hooks it supports), `invoke` (execute CDS for a hook), and `feedback` (record user actions). Hooks fire at defined points — `patient-view`, `order-select`, `order-sign` — with context (patient, orders being signed) and the CDS service returns cards (suggestions) the EHR displays. CDS Hooks + FHIR is the modern replacement for proprietary CDS interfaces.

### 34.4 SMART on FHIR: authorization and app ecosystem

**SMART (Substitutable Medical Applications, Reusable Technologies)** on FHIR is the authorization framework for third-party apps accessing FHIR APIs. SMART uses **OAuth 2.0** flows: **standalone launch** (app launches from its own UI, user authorizes access), **EHR launch** (app launches from within the EHR with context — patient, encounter), **backend services** (server-to-server with client credentials). Scopes define access: `patient/*.read` (read all patient resources), `patient/Observation.read` (read observations only), `launch/patient` (get patient context), `offline_access` (refresh tokens).

The **SMART App Launch** framework defines how apps integrate with EHRs: the EHR acts as OAuth authorization server, the app requests scopes, the user consents, and the app receives access/refresh tokens for FHIR API calls. **SMART on FHIR** is the US Core-aligned implementation; **SMART Health IT** maintains the specification and testing tools.

The app ecosystem — patient portals, clinical decision support apps, population-health dashboards, research tools — is the payoff of FHIR+SMART: any app conforming to the standards can run against any conforming EHR. The engineering reality is messier: EHR FHIR implementations vary in profile conformance, search performance, subscription support and terminology binding; apps must handle heterogeneity gracefully.

### 34.5 Implementation guides and conformance

**Implementation Guides (IGs)** are FHIR's packaging mechanism for domain-specific standards: US Core (US baseline), Da Vinci projects (Prior Authorization Support, Coverage Requirements Discovery, Documentation Templates and Rules, PDex — Payer Data Exchange, HRex — Health Record Exchange, CDex — Clinical Data Exchange), IPS (International Patient Summary), and specialty IGs (oncology mCODE, genomics, public health). Each IG defines profiles, extensions, value sets, operations and conformance requirements for a specific use case.

**Conformance** is verified through testing: the **Inferno** test suite (ONC-certified) tests FHIR server conformance against IGs; **Touchstone** (AEGIS) provides testing for HL7 standards including FHIR; vendor-specific testing varies. **National Directory** (HL7 FHIR registry) catalogs FHIR implementations and endpoints.

The production reality: FHIR is increasingly the exchange standard for new integrations (patient access APIs mandated by the 21st Century Cures Act use FHIR), but **legacy systems still speak HL7 v2 and CDA** — most production interoperability is hybrid, with FHIR for new APIs and v2/CDA for existing workflows. The transition is gradual: FHIR servers often sit in front of legacy systems, translating FHIR↔v2/CDA at the boundary (the **FHIR facade** pattern).

---

## 35. EXCHANGE INFRASTRUCTURE — INTERFACES, NETWORKS AND IDENTITY

### 35.1 Interface engines: the middleware layer

Chapter 25 introduced interface engines; here we examine the engineering. An interface engine (Rhapsody, Mirth Connect, Cloverleaf, Iguana) is middleware that routes, transforms and monitors messages between systems. Core functions:

- **Message routing** — receive messages from source systems (HL7 v2 over TCP/MLLP, file drops, HTTP), identify the destination (by message type, sending application, or routing rules), and deliver to the target system.
- **Transformation** — convert between formats (HL7 v2 → FHIR, HL7 v2 version upgrade, field mapping between different v2 implementations) using mapping tools or custom code.
- **Queue management** — store-and-forward: messages queue when the destination is unavailable, retry with backoff, alert on persistent failures. Queue depth and age are key monitoring metrics.
- **Acknowledgment handling** — generate and process ACK messages, track delivery status.
- **Error handling** — dead-letter queues for malformed messages, error notification to interface analysts, replay capabilities.
- **Audit and monitoring** — log every message (sent, received, transformed, delivered, failed) for troubleshooting and compliance.

Interface engines are typically deployed as **clusters** for high availability; a failed interface engine can halt clinical workflows (orders not reaching the lab, results not reaching the EHR), so they are critical infrastructure with their own downtime procedures.

**MLLP (Minimal Lower Layer Protocol)** is the TCP wrapper for HL7 v2 — a simple protocol with start-block (`<VT>`), end-block (`<FS><CR>`) and ACK/NAK control characters. Most v2 interfaces use MLLP over TCP port 2575 (or site-specific ports).

### 35.2 Health information exchange: patterns and networks

Chapter 14 surveyed HIE models; here we examine the engineering patterns. Exchange architectures:

- **Query-based (federated)** — the querying system sends a patient query (by demographics or identifier) to a network of sources; sources respond with matching records. This is the **XCA (Cross-Community Access)** IHE profile pattern and the **FHIR `$everything`** / payer-to-payer pattern. Advantage: data stays at source; disadvantage: query latency, source availability, patient-matching complexity.
- **Push-based** — sources push records to a central repository (the HIE); queryers retrieve from the repository. This is the **XDS.b (Cross-Enterprise Document Sharing)** pattern and the classic HIE model. Advantage: fast retrieval, data consolidated; disadvantage: data duplication, repository governance, patient-matching at ingestion.
- **Publish-subscribe** — sources publish events (new result, new note); subscribers receive notifications and pull details. This is the **FHIR Subscription** pattern and emerging event-driven HIE.

**XDS.b** is the IHE document-exchange profile: documents are registered in a **document registry** (metadata index) and stored in a **document repository** (the actual documents — typically C-CDAs); queryers use **XDS.b Query** to find documents by patient, document type, date, etc., then **XDS.b Retrieve** to fetch them. The **PIX (Patient Identifier Cross-referencing)** manager maps patient identifiers across domains — the identity-resolution service.

**QHINs (Qualified Health Information Networks)** under **TEFCA (Trusted Exchange Framework and Common Agreement)** are the US national exchange infrastructure: QHINs are organizations (e.g., CommonWell, Carequality, eHealth Exchange, and emerging participants) that connect to each other under the Common Agreement, enabling nationwide query-based exchange for treatment, payment, operations, public health, government benefits and individual access. The technical plumbing — which protocols (FHIR, IHE XCA, Direct), which trust frameworks (UDAP for dynamic trust, certificates), which patient-matching approaches — is still maturing; the policy framework (Common Agreement, QHIN Technical Framework) is established but implementation varies.

**Direct protocol** is the simpler push-based exchange: encrypted, authenticated email-like messages between **Health Information Service Providers (HISPs)** using SMTP with S/MIME or TLS. Direct is used for provider-to-provider document exchange (referrals, consult notes, discharge summaries) and is mandated by ONC certification. It's simpler than XDS.b but doesn't support federated queries or document registries.

### 35.3 Patient identity resolution at scale

Patient matching — determining whether two records refer to the same person — is the foundational problem of health information exchange. Every exchange requires matching: a query "John Smith, DOB 1965-03-12" must be matched against source-system records that may have different name formats, missing fields, nicknames, maiden names, or data-entry errors.

**Deterministic matching** uses exact or normalized field comparison: exact name + DOB + sex + address. Fast but brittle — misses matches with typos, name changes, or incomplete data.

**Probabilistic matching** uses weighted field comparisons with a score threshold: each field (name, DOB, address, phone, SSN-last-4) contributes weighted evidence; a match score above threshold indicates same person. Probabilistic matching handles typos and variations but requires tuning (weights, thresholds) and produces false positives/negatives that have patient-safety consequences (merging two different patients' records is a catastrophic error; failing to match the same patient's records fragments their care).

**Master Patient Index (MPI)** systems maintain the enterprise's authoritative patient list with merge/split capabilities. MPI quality metrics — duplicate rate, merge accuracy, survivorship rules (which record's data wins when records conflict) — propagate to every downstream system.

**RecordLinkage** and **match-merging** algorithms are active research areas: ML-based matching, graph-based identity resolution, and **privacy-preserving matching** (computing match scores without exposing raw identifiers — important for cross-organizational exchange where neither party wants to share full demographics). The **TEFCA** framework requires QHINs to support patient matching across networks; the Common Agreement specifies matching requirements but leaves implementation to QHINs.

**The consequences of matching errors are asymmetric**: a false negative (failing to match the same patient) fragments care — duplicate tests, medication errors from incomplete medication lists, missed diagnoses. A false positive (matching different patients) is catastrophic — one patient's records merged into another's chart, exposing PHI and potentially causing wrong-patient care. Systems therefore err toward false negatives (better to miss a match than merge wrongly), but this conservative bias means some true matches are missed, fragmenting care for patients with common names, incomplete demographics, or complex identity situations (transgender patients with name changes, immigrants with multiple naming conventions, patients without SSNs).

### 35.4 Data quality and provenance in exchange

Even when exchange works technically, **data quality** determines whether exchanged data is usable. A C-CDA from another system may have uncoded medications (free-text "lisinopril 10mg" vs. coded RxNorm), missing allergies, outdated problem lists, or narrative text without structured entries. The receiving system must decide: import the data as-is (preserving provenance but possibly unusable), map it to local codes (enabling use but introducing mapping errors), or quarantine it for human review.

**Provenance** — tracking where each data element came from, when, and under what authority — is increasingly required: for clinical decision-making (is this lab result from the sending system or our own?), for legal defensibility (who documented this?), and for data governance (what data can be used for what purpose). FHIR's `meta.source` and provenance resources, IHE's document metadata, and CDA's author/custodian elements all carry provenance; maintaining it through transformations and mappings is an engineering discipline.

**Data validation** at exchange boundaries — checking that required fields are present, codes are valid, values are in expected ranges — prevents garbage-in-garbage-out. **Terminology binding validation** — verifying that codes are valid in their declared code systems — catches mapping errors. **Conformance testing** — validating exchanged documents/messages against implementation guides — ensures syntactic correctness; semantic correctness (does the data mean what it should?) requires clinical validation.

---

## 36. NATIONAL AND REGIONAL EXCHANGE FRAMEWORKS

### 36.1 The federated national-EHR pattern

Many countries have pursued national or regional health information exchange through different architectural patterns. The **federated model** — exemplified by Estonia's X-Road, Denmark's MedCom, and the Netherlands' program — distributes data across source systems and provides a secure query/transport layer rather than a central repository. Estonia's X-Road is the most mature example: a decentralized data-exchange layer where each organization retains its own data, X-Road provides authenticated, logged, encrypted transport between them, and patients can view who accessed their data through a personal audit log. The engineering significance: no central point of failure, no data duplication, strong auditability — but requires every participant to implement the X-Road client and maintain service descriptions.

The **centralized model** — exemplified by the UK's former NHS Spine (Summary Care Record) and Australia's My Health Record — aggregates data into a central repository or index. Australia's My Health Record is a national opt-out shared health summary: a centralized repository where participating providers upload documents (CDA-based), patients can access their record, and providers can view summaries with patient consent or in emergencies. The engineering trade-offs: centralized repositories simplify access but create governance, security and data-quality challenges at national scale.

The **hybrid model** — increasingly common — combines a central index or broker with distributed sources: queries route to sources, results aggregate at the broker, documents may be stored centrally or referenced. TEFCA's QHIN model is architecturally hybrid: QHINs are centralized networks that federate to each other.

### 36.2 Regional and specialty networks

Below the national level, **regional health information organizations (RHIOs)** and **specialty networks** provide targeted exchange. US examples include the **CommonWell** network (large health systems exchanging patient records), the **Carequality** framework (federated query across participants), and disease-specific networks (e.g., cancer registries, transplant networks). Internationally, the **European Health Data Space (EHDS)** regulation (adopted 2024, phased implementation through 2029) establishes a cross-border health-data exchange framework for EU member states — patient summaries, e-prescriptions, medical imaging, lab results — with common standards (HL7 FHIR-based) and governance.

**OpenHIE (Open Health Information Exchange)** is an open-source architecture and community for building interoperable health data systems in low-resource settings — used in implementations across Africa, Asia and Latin America. OpenHIE defines atomic services (patient registry, terminology service, information source, imaging, reporting) that compose into national or regional exchanges, typically built on OpenMRS (the open-source EHR discussed in Chapter 23), DHIS2 (for aggregate public-health data) and FHIR/HL7 v2 interfaces. The engineering lesson: interoperability infrastructure doesn't require commercial platforms; open standards and open-source components can deliver exchange in resource-constrained settings.

### 36.3 Cross-border exchange

Cross-border exchange adds layers of complexity: differing privacy laws (GDPR in EU, HIPAA in US, local laws elsewhere), differing code systems (ICD-10 WHO vs. ICD-10-CM vs. national modifications), differing identifier systems (national IDs vs. none), and political/trust barriers. The **EU EHDS** addresses this through harmonized standards and a governance framework; the **US–EU Data Privacy Framework** and bilateral agreements address data-transfer legality. Technical approaches mirror domestic exchange — FHIR APIs, IHE profiles, terminology crosswalks — but with additional layers for legal basis, patient consent across jurisdictions, and data-residency requirements.

The **International Patient Summary (IPS)** — an HL7 FHIR implementation guide for a minimal patient summary document (allergies, medications, problems, results, procedures, immunizations) designed for unplanned care across borders — is the emerging standard for this use case. IPS documents are generated by FHIR servers, exchanged as FHIR Bundles or PDF/A, and are increasingly adopted for cross-border care (e.g., EU patients traveling, US patients abroad).

---

## 37. THE STANDARDS ECOSYSTEM — GOVERNANCE, TESTING AND IMPLEMENTATION

### 37.1 Who makes the standards

Health data standards are produced by a complex ecosystem of standards-development organizations (SDOs):

- **HL7 International** — FHIR, CDA, HL7 v2/v3, terminology services. Member-driven, ANSI-accredited, publishes standards free (FHIR) or for members (v2/v3 historically).
- **NLM (National Library of Medicine)** — SNOMED CT (US licensee), LOINC, RxNorm, UCUM — freely available US public standards.
- **CMS** — ICD-10-CM/PCS (US clinical modification of WHO ICD), HCPCS, quality measures (eCQMs).
- **AMA** — CPT (licensed, costly), and collaborates on standards.
- **CDC** — CVX vaccine codes, immunization registries, public-health reporting standards.
- **NCPDP** — pharmacy standards (SCRIPT, Telecom).
- **DICOM** — medical imaging (NEMA + RSNA + ACR + many vendors).
- **IHE (Integrating the Healthcare Enterprise)** — implementation profiles that constrain base standards for specific workflows — the "how to actually use the standard" layer.
- **Da Vinci Project** — HL7 FHIR implementation guides for US value-based care (prior auth, payer exchange, quality reporting).
- **ONC** — US certification requirements that mandate specific standards for EHR certification (the "Certified Health IT" program).
- **WHO** — ICD-11, ICD-10 (international version), International Classification of Functioning (ICF), and global terminology initiatives.
- **National/regional bodies** — e.g., NHS Digital (UK), Canada Health Infoway, Australia's Digital Health Agency — define national implementation guides and certification.

Standards governance — who decides what the standard says, how changes are made, how conflicting requirements are resolved — is as important as the technical content. HL7 uses work groups and ballots; NLM uses editorial boards; IHE uses planning committees and connectathons (interoperability testing events). Implementation guides (IGs) are where standards become deployable: they constrain base standards, define required profiles, and provide test cases.

### 37.2 Testing, certification and conformance

**Conformance testing** verifies that an implementation correctly implements a standard. The tools:

- **Inferno** (ONC, HL7 FHIR) — open-source test kit for FHIR server conformance against IGs (US Core, Da Vinci). Tests are executable scenarios derived from IG requirements.
- **Touchstone** (AEGIS) — commercial testing for HL7 standards including FHIR, CDA, v2.
- **NIST (National Institute of Standards and Technology)** — US federal testing for interoperability (e.g., the Direct protocol test suite).
- **Connectathons** — IHE events where vendors test implementations against each other in real time; the primary mechanism for pre-production interoperability validation.
- **Vendor-specific testing** — EHR vendors provide sandbox environments and test tools; payer FHIR APIs have their own conformance expectations.

**Certification** — ONC's "Certified Health IT" program in the US requires EHRs to meet specific interoperability, security and functionality criteria (including FHIR APIs for patient access); other countries have equivalent programs (e.g., NHS Digital's standards compliance, Australia's My Health Record conformance). Certification is necessary but not sufficient for interoperability: two certified systems can still fail to interoperate if they implement different IG versions, make different profile choices, or have data-quality issues.

### 37.3 Reference implementations and open-source tooling

The standards ecosystem is sustained by **reference implementations** — working software that demonstrates how to use a standard correctly:

- **HAPI FHIR** — the dominant open-source FHIR server (Java), used in production by many organizations and as the basis for commercial FHIR products.
- **Google Cloud Healthcare API** — managed FHIR store implementing US Core and Da Vinci IGs.
- **Microsoft FHIR Server for Azure** — open-source .NET FHIR server.
- **Firely Terminal** — open-source FHIR client for testing and development.
- **Simplifier.net** — FHIR IG publishing and collaboration platform.
- **Snowstorm** — open-source SNOMED CT terminology server.
- **Athena** (OHDSI) — OMOP vocabulary and ETL tooling.
- **OpenMRS** — open-source EHR with FHIR/HL7 interfaces, used globally especially in low-resource settings.
- **DHIS2** — open-source aggregate health-data platform for public health.

**Reference implementations serve two purposes**: they prove the standard is implementable (a standard without a working implementation is theoretical), and they provide starting points for implementers. The FHIR ecosystem's rapid growth — from specification (2014) to production APIs in most major EHRs within a decade — was accelerated by HAPI FHIR and cloud platforms making implementation accessible.

### 37.4 The implementation gap: standards vs. reality

The gap between standards and production interoperability is the domain's central engineering challenge. Standards specify what *can* be exchanged; implementation guides specify what *should* be exchanged for a use case; but **actual exchange** depends on: whether systems implement the standard correctly (conformance), whether they use compatible profiles (profile alignment), whether the data is clinically meaningful (semantic quality), whether the workflow supports the exchange (organizational adoption), and whether the governance supports ongoing maintenance (sustainability).

The recurring failure modes:

- **Profile drift** — implementations claiming conformance to an IG version but deviating in details that break consumers.
- **Version mismatch** — sender on IG v1.0, receiver expecting v2.0; FHIR's versioning (resources are backward-compatible but IGs version independently) requires negotiation.
- **Terminology binding failures** — required value sets not bound, or bound to deprecated codes.
- **Data-quality gaps** — required elements present but empty or uninformative (a Patient resource with `name` but no usable identifier for matching).
- **Operational failures** — interfaces that work in testing but fail under production load, downtime, or edge cases.

The engineering response is layered: conformance testing before production, monitoring in production (interface dashboards, data-quality metrics), incident management for exchange failures, and continuous improvement cycles driven by usage analytics. The standards themselves evolve — HL7 publishes releases, IGs version, code systems update — and implementations must track these changes on a maintenance cycle that is itself an informatics function.

### 37.5 The trajectory: where interoperability is heading

Several forces are reshaping the standards landscape. **FHIR's dominance for new APIs** is accelerating: the 21st Century Cures Act information-blocking rules and ONC certification requirements push EHR vendors toward FHIR-based patient-access APIs; payer-to-payer and provider-access APIs extend FHIR into coverage and claims data. **Bulk data export** (`$export`) enables population-level analytics without record-by-record queries — the foundation for learning-health-system and real-world-evidence pipelines (Chapter 24). **Event-driven exchange** (Subscriptions, TEFCA's eventual push/pull hybrid) moves interoperability from batch polling to near-real-time streams. **AI-ready data** — FHIR resources with UCUM units, SNOMED/LOINC/RxNorm codes, and provenance — is becoming the expected input format for clinical AI, creating pressure for cleaner data at the source. **Post-quantum cryptography** (Chapter 24) will eventually require re-engineering of the security layers beneath all these standards. And **patient-mediated exchange** — patients carrying their data via apps, wallets and portable records — shifts the trust and consent model from institution-mediated to patient-mediated, with SMART scopes and granular consent becoming the technical expression of patient autonomy.

The through-line is that interoperability is no longer a bilateral interface problem but an ecosystem problem: standards, implementation guides, testing tools, governance frameworks, certification programs and a growing app economy all interact. The informaticist's role is to navigate this ecosystem — choosing the right standards for the use case, implementing them correctly, validating conformance, monitoring production quality and maintaining the mappings and profiles that make exchange actually work in clinical practice.

---
