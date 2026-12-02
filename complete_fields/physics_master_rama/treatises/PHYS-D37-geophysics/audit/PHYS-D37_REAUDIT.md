---
title: "PHYS-D37 GEOPHYSICS — RE-AUDIT (post-ERRATA-01 verification)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/audit/PHYS-D37_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-25
date: "2026-11-25 · **Basis:** `audit/PHYS-D37_AUDIT.md` (second pass) + `installments/PHYS-D37-ERRATA-01.md`"
---
# PHYS-D37 GEOPHYSICS — RE-AUDIT (post-ERRATA-01 verification)

**Date:** 2026-11-25 · **Basis:** `audit/PHYS-D37_AUDIT.md` (second pass) + `installments/PHYS-D37-ERRATA-01.md`

## Verification of applied corrections

| Erratum | Verification | Result |
|---------|--------------|--------|
| N1 (Ex. 4.B geostrophic wind) | Re-derived: ∂p/∂x = 10² Pa/10⁵ m = 10⁻³ Pa/m; v_g = 10⁻³/(1.2×1.031×10⁻⁴) = 8.08 m/s ≈ 8.1 m/s | ✅ corrected text matches recomputation |
| N2 (Ex. 4.C δ ~ κ/U) | κ/U = 10⁻⁶/3.17×10⁻¹⁰ ≈ 3.2×10³ m | ✅ "~3 km" correct |
| N3 (Ex. 4.E Tikhonov) | numpy solve: G⁻¹d = [15.0, ~0]; (GᵀG+0.01I)⁻¹Gᵀd = [14.94, 0.072] | ✅ corrected values match |
| N4 (Ex. 5.D P travel time) | softened to order 5–6×10² s consistent with ~9–10 min teleseismic P at 60° | ✅ internally consistent |
| N5 (Ex. 5.H M₂ tide) | M₂ equilibrium amplitude 0.242 m (Cartwright–Tayler–Edden / Stewart tables); u_r = 0.6×0.242 ≈ 0.15 m | ✅ normalization corrected; ~30 cm p-p conclusion retained |
| N6 (Ex. 6.G GRACE) | ΔM = 1000×10¹⁰×0.01 = 10¹¹ kg; Δσ = 10 kg/m²; Δg ~ 2πGΔσ ~ 4×10⁻⁹ m/s² ~ 4×10⁻⁴ mGal | ✅ corrected; detectability statement now conservative and correct |
| N7 (Ex. 7.D tsunami shoaling) | Green's law A ∝ h^(−1/4): 0.5×200^{0.25} = 1.88 ≈ 1.9 m | ✅ correct physics restored |
| N8 (Ex. 7.L Chandler) | σ = (C−A)Ω/C → T = 2πC/[(C−A)Ω] ≈ 305–308 d rigid, ~433 d observed | ✅ formula now valid |
| N9 (Inst-17 nm line) | replaced with correct statement | ✅ |
| B-1 (B13) | Morley & Larochelle, *Geochronology in Canada* 8 (1964) 39–51 — confirmed via University of Toronto Press / Springer encyclopedia records | ✅ |
| B-2 (B32) | Chambers & Willis, *J. Atmos. Oceanic Technol.* 27 (2010) 1395–1402, DOI:10.1175/2010JTECHO738.1 — confirmed | ✅ |
| B33 | Landerer & Swenson WRR 48:W04531 — confirmed | ✅ annotation added |
| B35 | Altamimi et al. JGR 121:6109–6131 — confirmed | ✅ annotation added |
| B07 | venue/pages unconfirmed; work real; claims cited conservatively | ⚠️ flag retained — waived residual |

All inline corrections carry "*(Corrected 2026-11-25 per ERRATA-01 …)*" markers; `plan/BIBLIOGRAPHY.md` entries B13/B32 rewritten with verified citations.

## Residual open items (explicit)

1. **B07 page-range verification** — Proc. R. Soc. A 160 (1937) / BSSA 29 (1939) details unconfirmed; bibliography retains "(verify)" flag. Waived: real work, Level B/C citation, no fabricated content.
2. **Planetary-seismology bibliography depth** — flagged limitation in installment headers; infrastructure refs (B116–B118) present.
3. **Part 13 glossary depth** — categorized term lists vs ~350-term target; acceptable for reference-archive function.

## Re-audit conclusion

- CRITICAL: **0** · MAJOR: **0 remaining** (5 found and resolved) · MODERATE: **0 remaining** (6 found and resolved/waived) · MINOR: resolved/waived.
- First-pass audit (2026-11-24) missed the N-series defects; this second pass is the authoritative audit record.

**Status: scientifically sound, citation-controlled, audit-clean.** Recommended metadata status: `complete_audited`.
