---
id: is-012
title: "Information Governance, Data Governance, and Information Architecture"
domain: information_systems
subdomain: information_governance
abstract: "Information governance encompasses the policies, processes, and controls that ensure information assets are managed as strategic resources. This treatise covers the distinction between data governance and information governance, governance frameworks (DAMA-DMBOK, COBIT, ISO 38500), information lifecycle management, data quality, data lineage, information security governance, records management, and the organizational structures (data stewards, chief data officers) that make governance operational."
keywords: [information governance, data governance, DAMA-DMBOK, COBIT, ISO 38500, data stewardship, chief data officer, data lineage, records management]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["DAMA-DMBOK2", "COBIT 2019", "ISO/IEC 38500", "ARMA International records management standards", "Gartner Data Governance research"]
evidence_class: widely_accepted_practice
related: [is-011, is-004, is-001]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/41_INFORMATION_SYSTEMS/41_information_governance.md
document_type: document
last_reviewed: 2026-11-25
---

# Information Governance, Data Governance, and Information Architecture

Information governance is the overarching discipline of managing information as a strategic asset. It encompasses data governance (the management of structured data), records management (the control of records throughout their lifecycle), information security governance (the protection of information assets), and information architecture (the structural design of information environments). In practice, these disciplines overlap heavily; this treatise treats them as facets of a single governance challenge: how to ensure that information is accurate, accessible, secure, compliant, and valuable throughout its lifecycle.


## Information governance vs. data governance

The terms are often used interchangeably, but a useful distinction exists:

- **Data governance** focuses on structured, machine-processable data—databases, warehouses, data lakes. It addresses data quality, lineage, modeling, and access control for analytical and operational data.
- **Information governance** is broader: it encompasses all information assets regardless of format—documents, emails, records, media, knowledge, and the policies governing their creation, use, retention, and disposition. Information governance includes data governance as a subset.

In practice, most organizations implement a unified governance program that covers both, with data governance handled by data stewards and information governance overseen at a higher level.

## Governance frameworks

### DAMA-DMBOK

The Data Management Association's Body of Knowledge (DAMA-DMBOK2) is the most widely used data management framework. Its ten knowledge areas form a wheel: data governance (the hub), data architecture, data modeling, storage & operations, security, integration & interoperability, document & content management, reference & master data, data warehousing & BI, and metadata management. DAMA-DMBOK's central insight is that data governance is not a standalone function but the coordinating layer that makes all other data management activities coherent.

### COBIT

COBIT (Control Objectives for Information and Related Technologies), maintained by ISACA, is an IT governance framework covering governance and management of enterprise IT. It provides a governance framework (EDM: Evaluate, Direct, Monitor) and management objectives (APO, BAI, DSS, MEA domains). COBIT is widely used in regulated industries and government.

### ISO 38500

ISO/IEC 38500 is the international standard for corporate governance of IT. It establishes six principles—responsibility, strategy, acquisition, performance, conformance, human behavior—and is intentionally high-level, meant to guide boards and executives rather than prescribe implementation.

### ARMA and records standards

ARMA International and ISO 15489 provide the records management framework: classification, retention schedules, disposition, and audit trails. These are particularly relevant for legal compliance and regulatory requirements.

## The governance operating model

Effective governance is not a document but an operating model:

### Governance council / board

A cross-functional body that sets policy, resolves disputes, and approves major decisions. Typically includes business leaders, IT, legal, compliance, and privacy representatives.

### Chief Data Officer (CDO) / Chief Information Officer

The executive accountable for data/information as a strategic asset. The CDO role has grown from niche to mainstream as data has become central to competitive advantage. The CDO typically owns the governance program, data strategy, and data quality.

### Data stewards

Operational owners of specific data domains—customer data, product data, financial data. Stewards define standards, resolve data quality issues, and serve as the first point of contact for data questions.

### Data owners

Business leaders accountable for the data in their domain. Owners have the authority to make decisions about data use, access, and quality.

### Information architects

Design the structure of information environments—taxonomies, metadata schemas, information models—ensuring consistency and findability.

## Information lifecycle management

Information lifecycle management (ILM) governs information from creation through disposition:

1. **Create/capture**: information enters the organization through documents, transactions, communications, or systems. Capture should include appropriate metadata and classification.
2. **Store**: information is stored in appropriate systems with adequate security and redundancy.
3. **Use**: access controls ensure appropriate use; usage is monitored for compliance.
4. **Share**: information flows between systems and people through governed channels.
5. **Retain**: information is kept for the required period based on legal, regulatory, and business requirements.
6. **Archive**: information moves to long-term storage when active use declines.
7. **Dispose**: information is destroyed or transferred according to retention schedules, with audit trails.

The challenge is that most organizations manage only parts of this lifecycle—often storing everything indefinitely because disposal is politically difficult and legally risky.

## Data quality

Data quality is the fitness of data for its intended use. Dimensions include:

- **Accuracy**: does the data correctly represent reality?
- **Completeness**: are all required fields populated?
- **Consistency**: do different systems agree on the same facts?
- **Timeliness**: is the data current enough for its purpose?
- **Validity**: does the data conform to defined formats and ranges?
- **Uniqueness**: are there duplicates or conflicting records?

Data quality is managed through profiling, cleansing, monitoring, and stewardship processes. The cost of poor data quality is well-documented: Gartner estimated poor data quality costs organizations $12.9 million annually (2016 figure, still widely cited).

## Data lineage

Data lineage tracks the origin, transformations, and movements of data through systems. It answers: Where did this number come from? What transformations were applied? Who accessed it? Lineage is essential for debugging data issues, regulatory compliance (GDPR's right to explanation), impact analysis (what breaks if I change this?), and trust.

Lineage is implemented through metadata catalogs, data pipeline instrumentation, and manual documentation. Automated lineage extraction from code and pipelines is an active area of development.

## Information security governance

Information security governance ensures information assets are protected appropriately. It includes:

- **Information classification**: labeling data by sensitivity (public, internal, confidential, restricted).
- **Access control**: authentication, authorization, and least-privilege principles.
- **Encryption**: data at rest and in transit.
- **Incident response**: procedures for security breaches.
- **Audit**: logging and monitoring of access and changes.
- **Risk management**: identifying, assessing, and mitigating information risks.

Frameworks include ISO 27001/27002, NIST Cybersecurity Framework, and industry-specific standards.

## Information architecture within governance

Information architecture (IA) is the structural design of information environments: taxonomies, metadata schemas, navigation systems, and search. Within governance, IA provides the shared vocabulary and structure that makes governance enforceable. A well-designed taxonomy ensures that "customer" means the same thing everywhere; a consistent metadata schema ensures that classification is applied uniformly.

## Maturity models

Governance maturity is often assessed through models like:

- **CMMI**: Capability Maturity Model Integration, adapted for data management.
- **DCMM (Data Management Capability Maturity Model)**: EDMC's framework.
- **Gartner's Data Governance maturity model**: five levels from ad hoc to optimized.

Maturity models are useful for assessment but dangerous if treated as checklists—governance is a culture and operating model, not a certification.

## The governance challenge

Information governance fails when:

1. **It is treated as compliance theater**: policies exist but are not enforced or followed.
2. **It is centralized without business ownership**: IT imposes rules that business units circumvent.
3. **It is decentralized without coordination**: every department invents its own standards.
4. **It lacks executive sponsorship**: governance without authority is advisory.
5. **It measures activity rather than outcomes**: counting policies written rather than data quality improved.

The most successful governance programs are business-led, technology-enabled, and outcome-focused.

## Assessment

Information governance is the discipline that makes information trustworthy. It is not a technology problem but an organizational one: it requires clear ownership, enforceable policies, and a culture that values data as a strategic asset. The frameworks (DAMA, COBIT, ISO) provide structure; the operating model (councils, stewards, owners) provides execution; and the lifecycle processes provide consistency. As organizations become increasingly data-driven and AI-dependent, information governance transitions from back-office compliance to strategic necessity.

## A worked example: an information classification and handling policy

Governance becomes concrete when expressed as enforceable rules. Consider a simplified classification policy for a financial services firm:

- **Public**: marketing materials, published reports. No access restriction; may be shared externally without approval.
- **Internal**: general business documents, internal announcements. Authenticated employees only; may be shared with partners under NDA.
- **Confidential**: customer records, financial data, contracts. Role-based access; encryption at rest required; sharing requires data-owner approval; retained per schedule.
- **Restricted**: credentials, regulated PII, payment card data. Named-access only; mandatory MFA; no external sharing; retention and disposition logged.

The policy specifies, per class: storage requirements, access model, sharing rules, retention period, encryption standard, and audit obligations. A data steward operationalizes it—for example, by tagging `customer_id` fields in the CRM as Confidential, configuring field-level access controls, and scheduling quarterly access reviews. Without the steward layer, the policy is aspirational; without the policy, the steward has no authority.

## Measuring data quality quantitatively

Governance succeeds or fails on measurable quality. Standard metrics, each computable by profiling rules:

| Dimension | Example metric | Computation |
|---|---|---|
| Completeness | Null rate | `count(null) / count(*)` per mandatory field |
| Validity | Format conformance | share of values matching a regex/range/schema |
| Uniqueness | Duplicate rate | `1 − distinct(keys)/count(*)` per entity |
| Consistency | Cross-system agreement | share of records matching a reference system on join key |
| Timeliness | Freshness | `now − max(updated_at)` per feed |
| Accuracy | Ground-truth match | sampled comparison to authoritative source |

A practical governance program defines **service-level objectives (SLOs)** per dataset: e.g., "the customer master must maintain ≥99.5% completeness on email, ≤0.1% duplicate rate, and refresh within 24 hours of source updates." Data quality dashboards track these SLOs over time; breaches trigger steward workflows. The point is not perfect data—impossible and unnecessary—but *known, bounded* quality that downstream consumers can rely on.

## Lineage in practice: a concrete trace

A regulator asks: "How was the Q3 risk-adjusted capital figure in the board pack computed?" Answering requires lineage. The chain might be: GL transactions (SAP) → ETL job `load_gl_daily` → `finance.mart_gl` table → dbt model `risk_capital_q3` (which joins market-risk data from `risk.market_positions` and applies the capital formula) → semantic-layer metric `capital_ratio` → Power BI dashboard → board pack.

Each hop must record: source system, transformation logic, run timestamps, and responsible owner. Modern catalogs (OpenLineage, Collibra, Alation, DataHub) automate much of this extraction from orchestrators (Airflow, dbt, Spark) and SQL parsing. Where automation fails—spreadsheet extracts, manual adjustments—the governance program requires documented manual steps. Lineage also drives impact analysis: changing `market_positions` schema requires knowing every downstream model and dashboard affected, which the lineage graph answers directly.

## Retention and disposition: a worked schedule

Records management translates legal obligations into schedules. A simplified example for a US healthcare provider:

- Patient medical records: retain 10 years after last encounter (state law varies); then secure destruction.
- Billing records: retain 7 years (federal Medicare requirement); then archive to cold storage for audit window.
- Employee personnel files: retain 7 years after termination.
- Security logs: retain 1 year hot, 3 years cold.
- Marketing consent records: retain until consent withdrawn + 3 years.

The governance mechanics: a **records retention schedule** (the authoritative document), classification labels applied at capture, automated disposition jobs that enforce the schedule, legal holds that suspend disposition during litigation, and audit trails proving compliance. The failure mode is hoarding—"delete nothing, keep everything"—which inflates storage cost, expands breach blast radius, and can itself violate privacy law (GDPR's storage-limitation principle requires deletion when no longer necessary).

## RACI in governance programs

Most governance programs formalize accountability with RACI matrices per data domain:

- **Responsible**: data stewards who do the daily work.
- **Accountable**: the data owner (business leader) who can be asked "why is this data wrong?"
- **Consulted**: legal, privacy, security, architecture.
- **Informed**: consumers, auditors.

One accountable owner per domain is the non-negotiable rule; diffuse accountability is how governance fails. Where a domain crosses organizational boundaries (shared customer data between business units), a **data sharing agreement** specifies ownership, permitted uses, quality obligations, and dispute resolution.

## Governance metrics that matter

Activity metrics (policies written, meetings held) measure effort, not effect. Outcome metrics are harder but essential:

- **Data quality SLO attainment** per domain over time.
- **Time-to-resolution** for data incidents and quality tickets.
- **Coverage**: percentage of critical datasets with defined owners, classification, and lineage.
- **Consumption**: active users of governed datasets vs. shadow extracts.
- **Incident reduction**: repeat data-quality incidents declining quarter over quarter.

## Exercises

1. Draft a classification policy for a university covering student records, research data, and HR files. Specify retention periods and identify the legal drivers (FERPA, HIPAA if applicable).
2. Given a customer table with 50M rows, write the profiling queries (SQL or pseudocode) to compute the six quality metrics above.
3. Draw a lineage graph for a metric like "monthly recurring revenue" in a SaaS company: what sources, transformations, and consumers would it include?
4. A business unit refuses to adopt the enterprise customer master, citing local customization. As CDO, what governance mechanisms (policy, incentives, technical) would you deploy, and in what order?

## Further reading

- DAMA International, *DAMA-DMBOK2* — the reference data management body of knowledge.
- ISO/IEC 38500 — corporate governance of IT.
- COBIT 2019 (ISACA) — IT governance and management objectives.
- ARMA International, *Generally Accepted Recordkeeping Principles*; ISO 15489 — records management.
- DAMA, "Data Management Body of Knowledge" webinars and the *DAMA Guide to the Data Management Body of Knowledge*.

## Master data management: governance's hardest case

Master data management (MDM) deserves separate treatment because it concentrates every governance difficulty into one domain: **master data**—customers, products, suppliers, employees—is the data everything else joins to, so errors propagate everywhere.

The MDM operating model typically includes:

- **Identification and matching**: deduplication across source systems using deterministic rules (exact keys) and probabilistic matching (fuzzy name/address similarity, Fellegi-Sunter-style record linkage).
- **Survivorship rules**: when two systems disagree on a customer's phone number, which wins? Common policies: most-recent-update wins, source-of-record system wins, or manual steward adjudication for high-value conflicts.
- **Golden record creation**: the MDM hub maintains the authoritative merged record; source systems either consume it back (centralized) or are reconciled against it (registry/federated style).
- **Stewardship queues**: ambiguous matches and conflicts route to human stewards rather than being auto-resolved—precision over recall for irreversible merges.

The governance failure mode is the "MDM project that never ends": organizations attempt to perfect the golden record before any consumer adopts it. Successful programs deliver value incrementally—publish the customer master to one high-value use case first, prove it beats the legacy extracts, then expand.

## Privacy governance as a distinct layer

Modern information governance must incorporate privacy obligations that data governance alone does not cover:

- **GDPR/CCPA rights management**: subject access requests, right-to-erasure, data portability. Erasure is technically hard—data replicates across warehouses, caches, backups, and derived datasets; governance must define how erasure propagates (crypto-shredding, lineage-driven deletion).
- **Purpose limitation**: data collected for one purpose cannot be freely repurposed; governance records the declared purpose per dataset and audits usage against it.
- **Data protection impact assessments (DPIAs)**: required for high-risk processing; governance provides the review gate.
- **Consent management**: tracking and honoring consent states across channels.

Privacy engineering is emerging as the technical counterpart: privacy-by-design architectures, differential privacy for analytics, and synthetic data for development. Governance sets the policy; engineering implements the mechanism.

## Information governance in the age of AI

AI systems introduce governance questions that traditional frameworks didn't anticipate:

- **Training data governance**: what data may be used to train models? Consent, licensing, and purpose-limitation all apply to training corpora.
- **Lineage for models**: which datasets produced which model versions? Regulatory regimes (EU AI Act, emerging US state laws) increasingly require this.
- **Output governance**: AI-generated content needs provenance, confidence scoring, and human review for high-stakes uses.
- **Drift monitoring**: models degrade as input data drifts; governance extends to model performance and bias monitoring.

The CDO/CDO-adjacent role is evolving toward **Chief Data & AI Officer** in many organizations—governance scope expanding from data assets to the models built on them.

## Exercises (continued)

5. Design survivorship rules for a product master where three systems (ERP, PIM, e-commerce) disagree on product attributes. Which attributes get which policy and why?
6. A GDPR erasure request arrives for a customer whose data exists in 12 systems. Draw the deletion workflow including backups and derived analytics.
7. A team proposes training a churn model on all historical customer data. What governance questions must be answered before approval?

## Governance tooling landscape

The tooling market for information governance has consolidated into a few categories:

- **Data catalogs**: Collibra, Alation, Atlan, DataHub (open source), Apache Atlas. They inventory assets, capture lineage, manage glossaries and ownership, and increasingly add data-quality and access-governance features.
- **Data quality platforms**: Great Expectations, dbt tests, Soda, Monte Carlo, Anomalo. They operationalize the quality SLOs described above—profiling, monitoring, alerting, and incident routing.
- **Master data management**: Informatica MDM, Reltio, Profisee, and cloud-native variants (SAP MDG, Salesforce Data Cloud).
- **Policy and access governance**: Immuta, Privacera, Okera, BigID — translating classification policies into enforced access controls on warehouses and lakes.
- **Records management**: OpenText, Veritas, Hyland for physical/digital records; retention often partially automated through these platforms.

The durable pattern: no single tool governs information. Catalogs know *what exists and where*, quality tools know *whether it's trustworthy*, MDM platforms know *which copy is authoritative*, and access-governance tools know *who may see it*. Governance programs that buy one platform expecting it to solve everything consistently underdeliver.

## Governance cadence and operating rhythm

Sustainable governance is a rhythm, not a project:

- **Weekly/biweekly**: steward working sessions resolving data-quality tickets and ambiguities.
- **Monthly**: data-owner reviews of domain health—SLO attainment, incident trends, pending requests.
- **Quarterly**: governance council reviews—policy changes, major data-sharing agreements, maturity assessment updates.
- **Annually**: framework refresh—retention schedules validated against current law, classification policy reviewed, operating model assessed.

Programs that front-load a governance build-out and then lose cadence typically decay within 18 months; the organizations that sustain governance treat it like security or finance—an ongoing operating function with budget, staff, and executive attention.
