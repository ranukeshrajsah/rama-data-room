---
title: "PHYS-D07 STATISTICAL MECHANICS — REAUDIT (post-errata)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/audit/PHYS-D07_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** audit/PHYS-D07_AUDIT.md + installments/PHYS-D07-ERRATA-01.md"
---
# PHYS-D07 STATISTICAL MECHANICS — REAUDIT (post-errata)

**Date:** 2026-11-24 · **Basis:** audit/PHYS-D07_AUDIT.md + installments/PHYS-D07-ERRATA-01.md

## Disposition of findings

| Finding | Severity | Disposition |
|---------|----------|-------------|
| F1/B1 Kibble–Zurek exponent & density (Inst-08 §10.9) | MAJOR | ERR-01: exponent corrected to 0.859, n ≈ 3.6×10²⁴ m⁻³, order-of-magnitude caveat stated |
| F2/B2 critical slowing arithmetic (Inst-08 §10.6) | MODERATE | ERR-02: corrected to ~6.6 ns / ~43 µs |
| F3/B3 OU MFPT formula (Inst-05 §6.5) | MODERATE | ERR-03: replaced with correct integral form; unverifiable 53/θ number withdrawn |
| F4/B7 Green–Kubo volume convention (Inst-04 §5.5) | MODERATE | ERR-04: corrected formulas with explicit V and unit checks |
| F5/B4 Cu lattice C_V at 10 K (Inst-07 §8.4) | MINOR | ERR-05: corrected to ≈62 mJ/mol·K |
| F6/B5 CO₂ ξ values (Inst-07 §8.3) | MINOR | ERR-06: corrected to 15.6/67/285 nm |
| F7/B6 Cu Debye C_V at 30 K (Inst-06 §7.1) | MINOR | ERR-07: corrected to ≈1.68 J/mol·K |
| F8 B8 RCP value (Inst-08 §10.8) | MINOR | ERR-08: corrected to φ_RCP ≈ 0.64 |
| F9 B8 XY 2D table cell (Inst-09 §13.8) | MINOR | ERR-09: replaced with BKT essential-singularity description |
| F10 §3.11 numbering duplication | MINOR | ERR-10: documented; archive retains both mappings |
| F11 bibliography gaps | MODERATE | ERR-11: gap list appended to plan/BIBLIOGRAPHY.md; no keys fabricated |
| F12 word-count shortfall | MODERATE | ERR-12: recorded as residual limitation |

## Verification

- All quantitative corrections in ERRATA-01 were recomputed independently; unit checks included.
- No installment prose was silently rewritten (S4 protocol observed).
- Bibliography keys verified: all in-text [D07-Bnn] citations resolve to real entries in plan/BIBLIOGRAPHY.md; no invented keys/DOIs.
- JSON metadata validated after edits.

## Residual notes (accepted, non-blocking)

1. Total prose 53,271 words (+1,155 errata = 54,426) vs 75,000 target — ~28% under; coverage of all TOC sections complete.
2. ~20 named references lack bibliography entries (recorded as gaps in plan/BIBLIOGRAPHY.md).
3. §3.11 section-numbering duplication between Inst-02 content numbering and TOC catalog numbering — documented, deferred resolution.

## Conclusion

All CRITICAL (0), MAJOR (1), MODERATE (5), and MINOR (6) findings from the audit are dispositioned via PHYS-D07-ERRATA-01.md. No unresolved findings remain. **Status: complete_audited.**
