---
title: "13 — Data Governance and Compliance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/13_DATA_GOVERNANCE_COMPLIANCE.md
document_type: document
last_reviewed: 2026-11-30
pii_detection: "automated tools (Presidio, AWS Macie, Azure Purview) scan data for PII — names, emails, SSNs, credit card numbers."
---
# 13 — Data Governance and Compliance

## 13.1 Data governance framework

**Data governance** is the set of policies, procedures, and controls that ensure data is managed as a strategic asset — accurate, secure, compliant, and accessible to those who need it. In finance, governance is critical for: regulatory compliance (SEC, FINRA, GDPR, CCPA), risk management, and operational integrity.

**Governance components:**
- **Policies:** rules for data usage, access, retention, and quality.
- **Procedures:** processes for data management, incident response, and audits.
- **Controls:** technical and administrative safeguards.
- **Roles:** data stewards, owners, custodians, consumers.
- **Metrics:** data quality scores, compliance rates, incident counts.

## 13.2 Regulatory requirements

### 13.2.1 GDPR (EU)

- **Personal data:** any data relating to an identifiable person.
- **Lawful basis:** consent, contract, legal obligation, vital interests, public task, legitimate interests.
- **Rights:** access, rectification, erasure, portability, restriction, objection.
- **Data protection officer (DPO):** required for large-scale processing.
- **Breach notification:** 72 hours to supervisory authority.
- **Data residency:** data must stay in EU unless adequate protection.

### 13.2.2 CCPA/CPRA (California)

- **Consumer rights:** know, delete, opt-out of sale, non-discrimination.
- **Business obligations:** disclose data collection, honor requests, maintain records.
- **Sensitive personal information:** additional protections.

### 13.2.3 SOC 2

- **Trust services criteria:** security, availability, processing integrity, confidentiality, privacy.
- **Audit:** annual audit by CPA firm — Type I (design) or Type II (operating effectiveness).
- **Controls:** access control, change management, incident response, vendor management.

### 13.2.4 Financial regulations

- **SEC Rule 17a-4:** broker-dealer recordkeeping — 6 years retention, WORM storage.
- **FINRA Rule 4511:** books and records — 6 years retention.
- **MiFID II:** transaction reporting, best execution, market abuse surveillance.
- **Basel III:** risk data aggregation, reporting (BCBS 239).

## 13.3 Data classification

Classify data by sensitivity:

- **Public:** market data, published reports — no restrictions.
- **Internal:** positions, P&L, strategy — access restricted to authorized personnel.
- **Confidential:** client data, trading strategies — strict access control.
- **Restricted:** PII, credentials, encryption keys — highest protection.

**PII detection:** automated tools (Presidio, AWS Macie, Azure Purview) scan data for PII — names, emails, SSNs, credit card numbers.

## 13.4 Access control

### 13.4.1 Authentication

- **SSO:** single sign-on via SAML/OIDC — centralized authentication.
- **MFA:** multi-factor authentication — required for sensitive access.
- **Service accounts:** for machine-to-machine access — with scoped permissions.

### 13.4.2 Authorization

- **RBAC:** role-based access control — assign permissions to roles, roles to users.
- **ABAC:** attribute-based access control — permissions based on attributes (department, project, data sensitivity).
- **Column-level security:** restrict access to specific columns (e.g., hide salary column).
- **Row-level security:** restrict access to specific rows (e.g., only own trades).

### 13.4.3 Data masking and anonymization

- **Masking:** replace sensitive values with fake values — `123-45-6789` → `XXX-XX-XXXX`.
- **Anonymization:** remove identifying information — irreversible.
- **Pseudonymization:** replace identifiers with pseudonyms — reversible with key.
- **Differential privacy:** add noise to protect individual privacy — for aggregate queries.

## 13.5 Data retention and deletion

- **Retention policies:** define how long data is kept — regulatory requirements, business needs.
- **Legal hold:** suspend deletion for litigation or investigation.
- **Secure deletion:** ensure deleted data is unrecoverable — cryptographic erasure, secure wiping.
- **Right to erasure:** GDPR requires deleting personal data on request — must propagate to all copies.

## 13.6 Audit and compliance monitoring

- **Audit logs:** record all data access, modifications, and deletions.
- **Compliance dashboards:** track compliance metrics — data quality, access violations, retention compliance.
- **Regular audits:** internal and external audits — SOC 2, ISO 27001, regulatory exams.
- **Incident response:** procedures for data breaches, security incidents, and compliance violations.

## 13.7 Governance tools

- **Data catalogs:** DataHub, OpenMetadata, Collibra — metadata, lineage, classification.
- **Data quality:** Great Expectations, Soda, Monte Carlo — quality monitoring.
- **Access control:** Okta, Auth0, AWS IAM — authentication and authorization.
- **DLP (Data Loss Prevention):** Symantec, McAfee, Microsoft Purview — prevent data leaks.
- **GRC platforms:** ServiceNow, Archer, MetricStream — governance, risk, compliance.

## 13.8 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — security chapters.
- GDPR official text: https://gdpr-info.eu
- CCPA official text: https://oag.ca.gov/privacy/ccpa
- AICPA SOC 2: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2
- SEC Rule 17a-4: https://www.sec.gov/rules/final/34-38245.htm
- FINRA Rule 4511: https://www.finra.org/rules-guidance/rulebooks/finra-rules/4511
- Basel Committee BCBS 239: https://www.bis.org/bcbs/publ/d239.htm
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
