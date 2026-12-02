---
title: "49_QUALITY_AUDITS — Quality Audit Archive"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/README.md
document_type: index
last_reviewed: 2026-11-30
---
# 49_QUALITY_AUDITS — Quality Audit Archive

Quality assurance layer for the Astronomy & Astrophysics Master Corpus.
Audits measure content against `01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0
and the 522-domain taxonomy in `01_CORPUS_ARCHITECTURE/TAXONOMY_MAP.md`.

## Files

| File | Description | Status |
|------|-------------|--------|
| `audits.md` | Comprehensive quality audit report QA-001 (2026-11-24): domain completeness, structural compliance, word counts, numerical spot checks, citation quality, evidence labels, data integrity, knowledge-graph consistency, duplicates, status accuracy | DRAFT COMPLETE |
| `audit_findings.csv` | Machine-readable findings register: 30 findings with severity (CRITICAL/MAJOR/MINOR/INFO), affected files, recommended actions | DRAFT COMPLETE |
| `structural_audit.md` | QA-002 structural completeness audit (2026-11-25): all 545 non-README .md files checked for frontmatter (domain_id/title/status), abstract/introduction, evidence labels, bibliography/references, glossary/further-study; plus department README.md check. 13 files flagged (9 in treatise departments), 3 infra dirs missing README.md | COMPLETE |

## Audit scope snapshot (QA-001)

- ~545 Markdown files; ~508 treatises; ~1.74M words
- 507/522 taxonomy domains covered (97.1%)
- Spot-checked numerics: 0 errors in ~15-value sample
- Key issues: dept-28 domain_id scheme, 5 departments with missing
  domains, systemic word-count shortfall (median 3,215 w), stale
  REGISTRY/CHANGELOG, 6 malformed CSV rows

## How to use

- `audit_findings.csv` rows with `status=OPEN` are the live remediation
  queue; update `status` (OPEN → IN PROGRESS → RESOLVED) as fixes land.
- Re-run audits after major content waves; bump audit ID (QA-002, …).
- Department verification passes (STANDARDS §10) should resolve findings
  before any department is promoted to AUDITED.
