---
title: Freshness and Review Schedule
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/07_FRESHNESS_REVIEW_SCHEDULE.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** ensure corpus content remains current and accurate over time · **Applies to:** all divisions"
---
# Freshness and Review Schedule

**Division:** 41_QUALITY_AUDITS · **Purpose:** ensure corpus content remains current and accurate over time · **Applies to:** all divisions

Technical content decays: regulations change, models are superseded, software versions update, and market practices evolve. A freshness schedule defines when each document type must be reviewed, who is responsible, and what triggers an out-of-cycle review.

## 1. Freshness tiers

Documents are assigned to freshness tiers based on volatility of the underlying subject matter:

| Tier | Description | Examples | Review frequency |
|---|---|---|---|
| **T1 — Volatile** | Changes frequently; requires regular updates | Regulation (Basel, MiFID), software versions, market data | Quarterly (every 3 months) |
| **T2 — Moderate** | Changes occasionally; stable core with updates | Derivatives pricing, risk models, ML methods | Semi-annually (every 6 months) |
| **T3 — Stable** | Rarely changes; foundational theory | Probability theory, linear algebra, basic statistics | Annually (every 12 months) |
| **T4 — Historical** | Static; historical record or classic theory | History of finance, classic papers, biographies | Every 3 years or on major anniversary |


## 2. Freshness assignment

Each document is assigned a freshness tier based on:
- **Subject matter volatility:** does the topic change frequently?
- **Regulatory dependency:** does the content depend on current regulations?
- **Software dependency:** does the content reference specific software versions?
- **Market dependency:** does the content reference current market conditions or data?

### Tier assignment rules

**T1 (Volatile):**
- Any document in divisions 25 (Regulation), 26 (Financial Institutions), 27 (Macro Finance) that references current regulations
- Any document in division 39 (Implementation Code) that uses specific software versions
- Any document that references market data, statistics, or current market conditions

**T2 (Moderate):**
- Divisions 05–07 (Derivatives, Volatility, Fixed Income) — models evolve but core theory stable
- Divisions 10–12 (Risk, Portfolio, Trading) — methods evolve, principles stable
- Divisions 15–16 (ML, Statistics) — algorithms improve, fundamentals stable
- Division 18–20 (Data, Software, Research) — tools update, principles stable

**T3 (Stable):**
- Divisions 02–03 (Mathematical Foundations) — foundational theory rarely changes
- Division 04 (Financial Economics) — core economic theory stable
- Historical sections of any division

**T4 (Historical):**
- Division 37 (Academic Literature) — classic papers are static
- Historical case studies and timelines
- Biographical or historical content

## 3. Review schedule

### Quarterly reviews (T1)

**Trigger:** scheduled or regulatory change

**Scope:**
- All T1 documents
- Any document flagged for currency issues
- Documents referencing software versions released in last quarter

**Actions:**
- Verify regulatory references are current
- Check software version references
- Update market statistics and examples
- Verify links and citations still valid

**Owner:** division owner + subject matter expert

**Timeline:** complete within 2 weeks of scheduled review

### Semi-annual reviews (T2)

**Trigger:** scheduled

**Scope:**
- All T2 documents
- Spot-check 10% of T3 documents for accuracy

**Actions:**
- Verify formulas and methods against current best practices
- Check for new research or methods that supersede content
- Update examples with recent data if applicable
- Verify citations and references

**Owner:** division owner

**Timeline:** complete within 4 weeks of scheduled review

### Annual reviews (T3)

**Trigger:** scheduled

**Scope:**
- All T3 documents
- Comprehensive accuracy check

**Actions:**
- Verify all formulas and derivations
- Check for notation consistency
- Verify citations and references
- Update "last reviewed" date

**Owner:** division owner + peer reviewer

**Timeline:** complete within 8 weeks of scheduled review

### Triennial reviews (T4)

**Trigger:** scheduled or major anniversary

**Scope:**
- All T4 documents
- Historical accuracy verification

**Actions:**
- Verify historical facts and dates
- Check for newly discovered historical information
- Update bibliography if new sources found
- Update "last reviewed" date

**Owner:** division owner

**Timeline:** complete within 12 weeks of scheduled review

## 4. Out-of-cycle review triggers

Reviews are triggered outside the regular schedule by:

| Trigger | Affected documents | Response time |
|---|---|---|
| **Regulatory change** | All documents referencing the regulation | 2 weeks |
| **Major market event** | Documents with market examples or statistics | 4 weeks |
| **Software deprecation** | Documents referencing deprecated software | 2 weeks |
| **New research breakthrough** | Documents on related topics | 8 weeks |
| **User-reported error** | Specific document(s) | 1 week |
| **Citation failure** | Documents citing broken/dead links | 2 weeks |
| **Security vulnerability** | Documents with code examples | 1 week |

## 5. Freshness metrics

Track corpus freshness:

- **Documents reviewed in last quarter:** ___
- **Documents overdue for review:** ___
- **Average document age (days since last review):** ___
- **% documents current (reviewed within tier frequency):** ___
- **% documents with outdated citations:** ___
- **% documents with outdated software references:** ___

## 6. Review documentation

For each review, document:

| Field | Description |
|---|---|
| **Document** | File path |
| **Review date** | Date of review |
| **Reviewer** | Person who conducted review |
| **Freshness tier** | T1/T2/T3/T4 |
| **Changes made** | List of updates (if any) |
| **Issues found** | List of issues (if any) |
| **Next review due** | Date of next scheduled review |
| **Status** | Current / Updated / Requires major revision |

## 7. Escalation for overdue reviews

If a document is overdue for review:
- **1 month overdue:** reminder to division owner
- **3 months overdue:** escalate to corpus manager
- **6 months overdue:** flag document as "potentially outdated" in index
- **12 months overdue:** remove from "current" section, move to "archive"

## 8. Automation opportunities

- **Link checking:** automated weekly scan for dead links
- **Software version checking:** automated scan for deprecated packages
- **Citation checking:** automated verification of DOI/URL resolution
- **Regulatory monitoring:** automated alerts for regulatory changes
- **Market data updates:** automated refresh of statistics and examples

## 9. References

- Internal: `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` (quality scoring)
- Internal: `41_QUALITY_AUDITS/06_COVERAGE_GAP_METHODOLOGY.md` (gap analysis)
- ISO 9001:2015 clause 7.5.3 (control of documented information)
- NISO RP-8-2008 (journal article versioning)
