---
title: "09. Data Privacy in Finance: GDPR, CCPA, and the Regulatory Landscape"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/09_data_privacy.md
document_type: document
last_reviewed: 2026-11-30
---
# 09. Data Privacy in Finance: GDPR, CCPA, and the Regulatory Landscape

## 9.1 Introduction

Financial institutions handle vast amounts of personal data — customer identities, transaction histories, credit scores, biometric data for authentication. Privacy regulation — the EU's General Data Protection Regulation (GDPR) and the California Consumer Privacy Act (CCPA) — imposes strict requirements on how this data is collected, used, stored, and shared. This chapter develops the privacy framework for finance: GDPR's requirements, CCPA's provisions, the financial services exemptions, and the operational challenges.

**Canonical references.. GDPR (Regulation 2016/679); CCPA (Cal. Civ. Code §1798.100); EDPB guidelines; ICO guidance; "GDPR for Financial Services" literature; SEC/FINRA privacy rules.

## 9.2 GDPR: The European Framework

### 9.2.1 Scope

GDPR applies to any organization processing personal data of EU residents — regardless of where the organization is located. It covers:

- **Personal data**: any information relating to an identified or identifiable person.
- **Processing**: any operation on personal data (collection, storage, use, disclosure, deletion).
- **Data subjects**: the individuals whose data is processed.
- **Controllers and processors**: controllers determine purposes; processors act on instructions.

### 9.2.2 The lawful bases for processing

GDPR requires a lawful basis for processing:

- **Consent**: explicit, informed, freely given.
- **Contract**: necessary for contract performance.
- **Legal obligation**: required by law (e.g., AML/KYC).
- **Vital interests**: protection of life.
- **Public task**: official authority.
- **Legitimate interests**: balanced against data subject rights.

For financial services, the main bases are **contract** (account servicing) and **legal obligation** (AML/KYC, tax reporting).

### 9.2.3 Key rights

- **Right of access**: data subjects can request their data.
- **Right to rectification**: correct inaccurate data.
- **Right to erasure** ("right to be forgotten"): delete data in certain circumstances.
- **Right to data portability**: export data in a structured format.
- **Right to object**: object to processing (e.g., direct marketing).
- **Right to restrict processing**: limit processing in certain cases.

### 9.2.4 Financial services exemptions

GDPR has some financial services exemptions:

- **AML/KYC**: processing for anti-money laundering is a legal obligation — overrides erasure rights.
- **Credit reference**: credit reporting may be legitimate interest.
- **Risk management**: fraud prevention may be legitimate interest.

But the exemptions are narrow — most financial data processing must comply with GDPR fully.

## 9.3 CCPA: The California Framework

### 9.3.1 Scope

CCPA applies to for-profit businesses that:

- Have gross revenues >$25mm, OR
- Buy/sell/share personal information of 100,000+ consumers, OR
- Derive 50%+ of revenue from selling personal information.

It applies to California residents' data — extraterritorial like GDPR.

### 9.3.2 Consumer rights

- **Right to know**: what personal information is collected, used, shared.
- **Right to delete**: request deletion of personal information.
- **Right to opt-out**: opt out of sale of personal information.
- **Right to non-discrimination**: can't discriminate for exercising rights.

### 9.3.3 Financial services exemptions

CCPA exempts:

- **GLBA-covered information**: data covered by the Gramm-Leach-Bliley Act privacy rules.
- **FCRA-regulated data**: credit reporting data.
- **HIPAA data**: health information.

Most financial data is GLBA-covered — CCPA has limited applicability to banks/insurers.

## 9.4 GDPR vs. CCPA vs. Other Frameworks

| Feature | GDPR (EU) | CCPA (California) | GLBA (US) | PDPA (Singapore) |
|---|---|---|---|---|
| Scope | EU residents | California residents | US financial institutions | Singapore residents |
| Lawful basis | Required | Not required (opt-out) | Notice/consent | Consent |
| Penalties | Up to 4% revenue | Up to $7,500/violation | FTC enforcement | Up to S$1mm |
| Financial exemptions | Narrow | GLBA exempt | Core framework | None |
| Applicability | Broad | Medium | Financial only | Broad |

## 9.5 Operational Challenges for Financial Institutions

### 9.5.1 Data inventory and mapping

Firms must know what personal data they hold, where, and why — a major operational challenge. Most banks have hundreds of systems holding personal data.

### 9.5.2 Consent and lawful basis management

Firms must document the lawful basis for each processing activity — a complex compliance exercise.

### 9.5.3 Data subject rights fulfillment

Firms must respond to access, erasure, and portability requests within one month — requiring data search, extraction, and deletion capabilities.

### 9.5.4 Cross-border transfers

Transferring personal data outside the EU requires:

- **Adequacy decisions**: countries with adequate protection.
- **Standard contractual clauses (SCCs)**: contractual safeguards.
- **Binding corporate rules (BCRs)**: for intra-group transfers.

### 9.5.5 Data protection officer (DPO)

Firms must appoint a DPO — an independent role responsible for GDPR compliance.

## 9.6 Privacy in Financial Services Practice

### 9.6.1 Know Your Customer (KYC) vs. privacy

KYC requires collecting customer data for AML — a legal obligation that overrides privacy rights. The tension: how much data is "necessary" for KYC? GDPR requires data minimization — collect only what's needed.

### 9.6.2 Credit scoring and profiling

Credit scoring uses personal data to assess creditworthiness — must comply with GDPR (lawful basis, transparency, right to explanation). Automated decision-making has additional restrictions.

### 9.6.3 Marketing and profiling

Direct marketing requires consent or legitimate interest — and an opt-out mechanism. Profiling for marketing must be transparent.

### 9.6.4 Data breaches

Data breaches must be reported to regulators within 72 hours (GDPR) and to affected individuals if high risk. Financial institutions are prime targets for breaches — the reporting obligation is significant.

## 9.7 Worked Example: A Bank's GDPR Compliance

**Scenario**: A bank wants to share customer data with a third-party fintech for account aggregation (open banking).

**Analysis**: the bank needs a lawful basis — likely **consent** (customer explicitly consents to data sharing) or **contract** (the account aggregation service is part of the banking contract). The bank must:

- Disclose what data is shared and why.
- Obtain explicit consent.
- Ensure the fintech is GDPR-compliant.
- Honor erasure requests (delete data when customer closes account).
- Report breaches within 72 hours.

## 9.8 Summary

- **GDPR** = EU privacy framework: lawful basis, data subject rights, DPO, breach reporting, cross-border transfer rules.
- **CCPA** = California framework: right to know/delete/opt-out; GLBA exemptions limit applicability.
- **GLBA** = US financial privacy framework: notice/consent, opt-out for sharing.
- **Operational challenges**: data inventory, lawful basis, rights fulfillment, cross-border transfers.
- **Financial exemptions**: AML/KYC, credit reporting, GLBA-covered data have limited privacy obligations.
