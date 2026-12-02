---
title: "PHYS-D20 — REAUDIT (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/audit/PHYS-D20_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-30
reaudit_of: "`audit/PHYS-D20_AUDIT.md` findings after application of `installments/PHYS-D20-ERRATA-01.md`."
---
# PHYS-D20 — REAUDIT (2026-11-24)

**Reaudit of:** `audit/PHYS-D20_AUDIT.md` findings after application of `installments/PHYS-D20-ERRATA-01.md`.

## Disposition of findings

| # | Severity | Finding | Disposition |
|---|----------|---------|-------------|
| 1 | MAJOR | Inst-09 WE7.4 HCl transition energy/wavelength numerically wrong | **RESOLVED** — ERRATA-01 E-01.1 supplies corrected values (4.26×10⁻²² J = 2.66 meV; λ≈0.47 mm; ν=642 GHz); verified against first-principles recomputation and CODATA HCl constants. Original text preserved per S4. |
| 2 | MODERATE | Inst-13 §9.2 garbled "m_e\nν\ntimes 10^3" | **RESOLVED** — ERRATA-01 E-01.2 supplies intended expression (m_nuclei/m_e ~10³–10⁵). |
| 3 | MINOR | Inst-10 WE7.8 "1.4%"/"1.3%" inconsistency | **RESOLVED** — ERRATA-01 E-01.3 confirms 1.3% as correct final value. |
| 4 | MINOR | Ellipsis in Inst-09 WE7.5 unit check; missing colons in Inst-09/12 headers | **RESOLVED (cosmetic)** — ERRATA-01 E-01.3 documents; no scientific impact. |
| 5 | MINOR | Inst-15 WE10.2 inline Gaussian→SI correction | **RESOLVED** — final SI value correct; documented in ERRATA-01 E-01.3. |
| 6 | MINOR | Edition-level ISBNs unverified (Inst-23) | **WAIVED WITH JUSTIFICATION** — all cited works are real and correctly identified at title/author/year level; ISBN verification deferred to bibliographic maintenance. Not a scientific error. |
| 7 | MODERATE | Installment numbering diverges from TOC plan rows | **WAIVED WITH JUSTIFICATION** — divergence is documented in every continuity record and the TOC actual-word mapping; content coverage, not file numbering, is authoritative per corpus convention. |

## Residual notes

- No CRITICAL findings were identified at any stage.
- The single MAJOR finding (HCl numerics) is corrected and verified.
- All MINOR/MODERATE findings are dispositioned as resolved or waived with justification.
- Bibliography keys [D20-B01]–[D20-B63] verified against plan/BIBLIOGRAPHY.md; no fabricated references.
- Total prose: 27 installments + 1 errata file, ~80,400 words, all 15 TOC parts + 9 supplements covered.

## Conclusion

All audit findings are dispositioned. Per AUDIT_PROMPT.md, status may advance to **complete_audited**.
