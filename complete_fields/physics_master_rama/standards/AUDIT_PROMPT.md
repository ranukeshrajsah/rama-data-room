---
title: "PHYSICS TREATISE — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/standards/AUDIT_PROMPT.md
document_type: meta
last_reviewed: 2026-11-30
---
# PHYSICS TREATISE — INDEPENDENT SCIENTIFIC AUDIT

*Run as a separate pass after all installments of a treatise exist. The auditor did not write the document.*

Act as an independent scientific reviewer. Do not rewrite or praise before completing the audit.

## Inputs

- All installment files in `treatises/<domain>/installments/`
- `plan/` files (reconnaissance, TOC, bibliography)
- `00_metadata.json`
- Relevant `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`

## Investigate (all 20)

1. Missing fundamental topics. 2. Missing specialized subdisciplines.
3. Incorrect physical explanations. 4. Mathematical errors. 5. Invalid derivations.
6. Dimensional inconsistencies. 7. Incorrect assumptions. 8. Misrepresented laws.
9. Unsupported scientific claims. 10. Fabricated/unverifiable references.
11. Historical inaccuracies. 12. Missing experimental evidence.
13. Theory/observation confusion. 14. Unclear terminology. 15. Unnecessary duplication.
16. Inadequate advanced material. 17. Missing open problems. 18. Missing interdisciplinary relationships.
19. Inadequate bibliography. 20. Inconsistencies with other corpus documents.

## For every issue

- Exact section. - Problem. - Scientific significance. - Severity. - Recommended correction. - Verification source needed.

Severity: **CRITICAL** (fundamental scientific/mathematical error) · **MAJOR** (significant omission/incorrect treatment) · **MODERATE** (incomplete explanation/insufficient depth) · **MINOR** (terminological/stylistic/organizational).

## Output — `audit/<DOMAIN>_AUDIT.md` with sections:

A. Scientific accuracy report. B. Mathematical integrity report.
C. Coverage and completeness report. D. Source verification report.
E. Missing topics and sections. F. Recommended corrections.
G. Final readiness assessment.

Do not mark complete merely because headings exist. The purpose is to discover what the author failed to recognize.

After audit: apply corrections as errata installments or dated correction notes; update `00_metadata.json` status to `complete_audited` only when CRITICAL and MAJOR issues are resolved or explicitly waived with justification.
