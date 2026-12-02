---
title: "PHYS-D11 ELECTROMAGNETISM — REAUDIT (post-errata verification)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/audit/PHYS-D11_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Trigger:** disposition of all findings in `audit/PHYS-D11_AUDIT.md` via `installments/PHYS-D11-ERRATA-01.md`."
---
# PHYS-D11 ELECTROMAGNETISM — REAUDIT (post-errata verification)

**Date:** 2026-11-24 · **Trigger:** disposition of all findings in `audit/PHYS-D11_AUDIT.md` via `installments/PHYS-D11-ERRATA-01.md`.

## Verification of dispositions

| Finding | Severity | Errata section | Recomputed check | Status |
|---|---|---|---|---|
| F1 capacitor U = 4.43×10⁻⁷ J | MAJOR | ERRATA-01 §1 | u·Ad = 4.43e-2 × 1e-5 = 4.43e-7 J; ½CV² = ½·8.85e-11·1e4 = 4.43e-7 J — consistent ✓ | DISPOSITIONED |
| F2 Friis P_r ≈ 4.0×10⁻⁷ W ≈ −34 dBm | MAJOR | ERRATA-01 §2 | 0.00625/15791 = 3.96e-7 W; 10log10(3.96e-4 mW) = −34.0 dBm ✓ | DISPOSITIONED |
| F3 §10.4 drafting artifacts | MODERATE | ERRATA-01 §3 | Clean derivation provided; induced charge −qa/r₀ = −0.5 µC verified against standard result | DISPOSITIONED |
| F4 §10.8 drafting artifacts | MODERATE | ERRATA-01 §4 | Gauge-invariance algebra rechecked: ΔE = χ₀ωk cosθ − χ₀ωk cosθ = 0; ΔB = ∇×∇χ = 0 ✓ | DISPOSITIONED |
| F5 glossary ~220 terms | MINOR | ERRATA-01 §5 | Separator count ≈ 219–230 → "~220" accurate | DISPOSITIONED |
| F6 citation padding | MINOR | ERRATA-01 §6 | Cosmetic; all keys map to BIBLIOGRAPHY entries 1–54 | DISPOSITIONED (no action) |

## Bibliography key verification

All in-text citations across the 12 installments + errata use keys within [D11-B1]–[D11-B54]; every key exists in `plan/BIBLIOGRAPHY.md` (54 entries). No fabricated or missing keys. PASS.

## Residual notes (non-blocking)

- Word count 67,459 vs 80,000 target: documented and accepted in the completion record; coverage of all TOC parts is complete.
- TOC Part 9 tail numbering quirk (10.0–10.4 vs 9.10–9.14): flagged in continuity records and audit; treatise internally consistent.
- Unpadded citation keys (D11-B1 vs D11-B01): cosmetic.
- Level B/C/D numerical parameters flagged inline throughout (steel μ_r, PP film E_bd, lightning parameters, Abraham–Minkowski status).

## Conclusion

No CRITICAL findings existed. Both MAJOR findings are corrected in ERRATA-01 with independently recomputed values. All MODERATE and MINOR findings are dispositioned. Per AUDIT_PROMPT.md and S4, the treatise may be marked **complete_audited**.

*End of reaudit.*
