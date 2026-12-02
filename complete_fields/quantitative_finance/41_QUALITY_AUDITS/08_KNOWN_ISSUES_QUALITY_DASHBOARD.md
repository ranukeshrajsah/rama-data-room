---
title: Known-Issues Register and Quality Metrics Dashboard
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/08_KNOWN_ISSUES_QUALITY_DASHBOARD.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** track known defects and monitor corpus quality · **Applies to:** all divisions"
---
# Known-Issues Register and Quality Metrics Dashboard

**Division:** 41_QUALITY_AUDITS · **Purpose:** track known defects and monitor corpus quality · **Applies to:** all divisions

The known-issues register documents every identified defect, its severity, and resolution status. The quality metrics dashboard aggregates audit results into actionable KPIs. Together they provide transparency and accountability for corpus quality.

## 1. Known-issues register format

Each issue is a row in the register with the following fields:

| Field | Description | Example |
|---|---|---|
| **Issue ID** | Unique identifier | ISS-2026-001 |
| **Date reported** | When issue was identified | 2026-01-15 |
| **Reporter** | Person or system that found issue | Auditor, user, automated check |
| **Document** | File path and line number | `05_DERIVATIVES/03_BS.md:145` |
| **Category** | Type of issue | Formula error, code bug, broken link, outdated info |
| **Severity** | Impact level | Critical / High / Medium / Low |
| **Description** | What's wrong | "Black-Scholes formula missing dividend term" |
| **Impact** | Who is affected | "Readers pricing dividend-paying options" |
| **Proposed fix** | How to fix | "Add continuous dividend yield q to formula" |
| **Assigned to** | Person responsible for fix | "Quant team" |
| **Target date** | When fix should be complete | 2026-02-01 |
| **Status** | Current status | Open / In Progress / Fixed / Verified / Won't Fix |
| **Resolution** | How it was fixed | "Added q parameter, updated examples" |
| **Verified by** | Person who confirmed fix | "Senior auditor" |
| **Verification date** | When fix was verified | 2026-02-03 |

## 2. Severity classification

| Severity | Definition | Examples | Response time |
|---|---|---|---|
| **Critical** | Material error that could cause financial loss or safety risk | Wrong VaR formula, incorrect regulatory requirement, dangerous code | 24 hours |
| **High** | Significant error that misleads practitioners | Wrong Greeks, incorrect calibration method, broken code example | 1 week |
| **Medium** | Minor error or gap that reduces quality | Typo in formula, outdated software version, missing cross-reference | 1 month |
| **Low** | Cosmetic issue or minor improvement | Formatting inconsistency, style suggestion, optional enhancement | 3 months |

## 3. Issue lifecycle

```
Reported → Triaged → Assigned → In Progress → Fixed → Verified → Closed
                ↓
            Won't Fix (with justification)
                ↓
            Deferred (with target date)
```

### Triage process

1. **Validate:** confirm issue is real (not false positive)
2. **Classify:** assign severity and category
3. **Prioritize:** based on severity and user impact
4. **Assign:** route to appropriate owner
5. **Document:** add to register with all required fields

### Resolution process

1. **Fix:** implement proposed fix or alternative
2. **Test:** verify fix resolves issue (for code, run tests)
3. **Review:** peer review the fix (for critical/high severity)
4. **Verify:** independent verification that issue is resolved
5. **Close:** mark as verified and closed in register

## 4. Quality metrics dashboard

The dashboard aggregates metrics from audits, reviews, and issue tracking:

### 4.1 Corpus health metrics

| Metric | Definition | Target | Current |
|---|---|---|---|
| **Total documents** | Number of .md files | — | ___ |
| **Total words** | Sum of all document word counts | — | ___ |
| **Documents audited** | % of documents with completed audit | 100% | ___% |
| **Average rubric score** | Mean composite score across all documents | ≥ 3.0 | ___ |
| **Documents scoring A/B** | % of documents with grade A or B | ≥ 80% | ___% |
| **Documents scoring C/D/F** | % of documents requiring revision | ≤ 20% | ___% |
| **Open critical issues** | Number of unresolved critical issues | 0 | ___ |
| **Open high issues** | Number of unresolved high issues | ≤ 5 | ___ |

### 4.2 Freshness metrics

| Metric | Definition | Target | Current |
|---|---|---|---|
| **Documents current** | % reviewed within freshness tier frequency | ≥ 90% | ___% |
| **Documents overdue** | % past due for review | ≤ 10% | ___% |
| **Average document age** | Mean days since last review | ≤ 180 | ___ days |
| **Outdated citations** | % of citations to sources > 5 years old | ≤ 20% | ___% |
| **Broken links** | % of internal/external links that are dead | 0% | ___% |

### 4.3 Coverage metrics

| Metric | Definition | Target | Current |
|---|---|---|---|
| **Topic coverage** | % of taxonomy topics with documents | ≥ 90% | ___% |
| **Deep coverage** | % of topics with deep/comprehensive coverage | ≥ 50% | ___% |
| **Implementation coverage** | % of topics with code examples | ≥ 30% | ___% |
| **Cross-reference coverage** | % of documents with "See also" sections | ≥ 80% | ___% |

### 4.4 Issue metrics

| Metric | Definition | Target | Current |
|---|---|---|---|
| **Total issues** | Number of issues in register | — | ___ |
| **Issues by severity** | Count per severity level | — | C:___ H:___ M:___ L:___ |
| **Mean time to fix** | Average days from report to resolution | ≤ 14 days | ___ days |
| **Reopen rate** | % of issues reopened after closure | ≤ 5% | ___% |
| **Issue trend** | Issues opened per month (last 6 months) | Decreasing | ___ |

### 4.5 Audit metrics

| Metric | Definition | Target | Current |
|---|---|---|---|
| **Audits completed** | Number of audits in last quarter | ≥ 10 | ___ |
| **Audit pass rate** | % of audits passing without major revisions | ≥ 70% | ___% |
| **Fact-check rate** | % of documents with completed fact-check | 100% | ___% |
| **Citation verification rate** | % of citations verified | ≥ 95% | ___% |

## 5. Dashboard visualization

The dashboard should be updated monthly and visualized as:

- **Traffic light indicators:** green (on target), yellow (at risk), red (off target)
- **Trend lines:** metrics over time (last 12 months)
- **Heatmap:** issues by division and severity
- **Pie charts:** issue distribution by category
- **Bar charts:** coverage by division

## 6. Escalation thresholds

Automatic escalation when:
- **Critical issues > 0:** immediate escalation to corpus manager
- **High issues > 10:** escalate to division owners
- **Average rubric score < 2.5:** escalate to quality committee
- **% current < 80%:** escalate to corpus manager
- **% audited < 90%:** escalate to audit coordinator

## 7. Review and reporting

- **Monthly:** update dashboard with latest metrics
- **Quarterly:** review trends, identify systemic issues
- **Annually:** comprehensive quality report with recommendations
- **On-demand:** ad-hoc reports for specific divisions or issues

## 8. References

- Internal: `41_QUALITY_AUDITS/02_CONTENT_QUALITY_RUBRIC.md` (scoring)
- Internal: `41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md` (checklist)
- ISO 9001:2015 clause 9.1 (monitoring, measurement, analysis, evaluation)
- ITIL Service Management (for issue tracking best practices)
