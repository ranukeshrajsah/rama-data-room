---
title: "PHYS-D17 GENERAL RELATIVITY — REAUDIT (post-errata)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/audit/PHYS-D17_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-25
date: "2026-11-25 · **Basis:** `audit/PHYS-D17_AUDIT.md` findings + `installments/PHYS-D17-ERRATA-01.md`"
---
# PHYS-D17 GENERAL RELATIVITY — REAUDIT (post-errata)

**Date:** 2026-11-25 · **Basis:** `audit/PHYS-D17_AUDIT.md` findings + `installments/PHYS-D17-ERRATA-01.md`

## Disposition of audit findings

| Finding | Severity | Disposition |
|---------|----------|-------------|
| A1 — Inst-03 WE5 tidal arithmetic (3 numeric errors) | MAJOR | **Corrected** via ERRATA-01 E1. Verified recomputation: Earth 3.07e-6 m/s²; BH@10r_s 1.03e7 m/s²; horizon ~1.8e9 g (1.7 m); 10⁶M☉ ~1.8e-3 g. Qualitative conclusions unchanged. |
| A2 — Inst-02 WE2 GPS intermediate step | MODERATE | **Corrected** via ERRATA-01 E2. Correct value 5.29e-10 (45.7 μs/day); final net +38.5 μs/day was already correct. |
| A3 — Inst-07 §7.10 inline unit retraction | MINOR | Accepted as-is (correct final result; pedagogical clutter noted). |
| F3 — invalid `-crossref` keys, single-digit citation padding | MINOR | **Resolved pre-audit** by mechanical normalization; all 50 distinct cited keys verified ∈ [1,60] of BIBLIOGRAPHY.md. |
| F4 — word count 54,375 vs 80,000 target | MODERATE | **Accepted variance** — within the 50k–100k band; all TOC parts/sections covered; Parts 9–15 are survey/archive/synthesis by design. |
| F5 — installment count 10 vs planned 9 | MINOR | Resolved — TOC and metadata updated. |
| E — missing topics | — | None blocking; boundary deferrals to D33/D34/D35/D42/D46/D47/D48 are intentional per `boundary_rulings`. |

## Verification performed

- Recomputed all numeric worked examples across installments (Schwarzschild radius, GPS redshift, tidal forces, g₀₀ unit check, ISCO energy 0.9428, junction-condition units, light deflection, Mercury 42.97″/century, quadrupole/binary formulas) — all now consistent with errata.
- Programmatic citation audit: zero invalid keys.
- Coverage audit: all §§1.1–15.5 present.

## Conclusion

All CRITICAL/MAJOR findings dispositioned. No CRITICAL findings existed. Status: **complete_audited**.
