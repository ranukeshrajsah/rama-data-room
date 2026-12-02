---
title: "PHYS-D10 ACOUSTICS & WAVE MECHANICS — REAUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/audit/PHYS-D10_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Following:** audit/PHYS-D10_AUDIT.md + installments/PHYS-D10-ERRATA-01.md"
---
# PHYS-D10 ACOUSTICS & WAVE MECHANICS — REAUDIT

**Date:** 2026-11-24 · **Following:** audit/PHYS-D10_AUDIT.md + installments/PHYS-D10-ERRATA-01.md

## Disposition of findings

| ID | Severity | Finding | Disposition |
|----|----------|---------|-------------|
| F-01 | MAJOR | Inst-07 §7.4.2 critical-distance worked example: energy density used as intensity; r_c = 14.8 m wrong; formula coefficient 0.14 wrong | **CORRECTED** via ERRATA-01 E-01: I_rev = W/ΣαS; r_c = √(QR/(16π)) ≈ 0.057√(QV/T₆₀); worked example → 1.60 m (intensity) / 0.80 m (SPL). Propagation to Inst-11 §13.2 noted in erratum. Original prose unmodified per S4. |
| F-02 | MINOR | Inst-10 §10.3 hard-sphere TS missing −6 dB | **CORRECTED** via ERRATA-01 E-02: TS = 10log(a²/4). |
| F-03 | MINOR | Inst-11 §13.1 glossary "DT, DT" typo | **CORRECTED** via ERRATA-01 E-03. |
| F-04 | MINOR | Bibliography #35, #53 uncited | **WAIVED** — acceptable for survey bibliography. |
| F-05 | MINOR | Inst-08 flag (ix) false alarm on shock-distance formula | **WITHDRAWN** — (5.25) verified correct; documentation note in ERRATA-01. |
| — | MODERATE | Word count 62,984 vs 75,000 target (~16% short) | **ACCEPTED WITH JUSTIFICATION** — all TOC sections covered; shortfall is depth in Parts 8–15, not missing content; treatise-level adequacy confirmed by coverage audit. Recorded in metadata residual notes. |
| — | MODERATE | §7.12 perceptual scope | **WAIVED** — introductory by design; psychoacoustics is a separate domain. |

## Verification performed

- E-01 corrections independently recomputed: I_rev = W/ΣαS = 1/32.2 W/m² per W; r_c(intensity) = √(32.2/4π) = 1.60 m; r_c(SPL) = √(32.2/16π) = 0.80 m. Both conventions now stated explicitly with the diffuse-field pressure–intensity factor-of-two explained.
- E-02: σ = πa² → TS = 10log(πa²/4π) = 10log(a²) − 6.02 dB ✓.
- E-03: trivial editorial fix.
- Citation audit re-run post-errata: no new keys introduced; all citations remain within plan/BIBLIOGRAPHY.md.

## Residual notes (carried forward, non-blocking)

1. Word-count shortfall accepted (see above).
2. Research flags (i)–(xii) from continuity records are dispositioned in Inst-11 §12.8/§13 and remain open *research* questions by design, not document defects.
3. Treatise is a survey/monograph at graduate level; specialist depth is delegated to cited monographs — consistent with MASTER_DIRECTIVE scope.

## Final status

**complete_audited.** All CRITICAL (0) and MAJOR (1) findings resolved via dated errata; MINOR findings corrected or waived with justification; no fabricated sources; coverage complete. The treatise PHYS-D10 (Acoustics & Wave Mechanics, 62,984 words, 11 installments + 1 errata) is approved for the corpus.
