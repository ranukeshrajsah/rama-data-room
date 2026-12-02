---
title: "PHYS-D29 AUDIT — Superconductivity & Superfluidity"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/audit/PHYS-D29_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** autonomous pipeline · **Scope:** all 10 installments, plan/, metadata"
standards: "standards/AUDIT_PROMPT.md (S1–S4 protocol)"
---
# PHYS-D29 AUDIT — Superconductivity & Superfluidity

**Audit date:** 2026-11-24 · **Auditor:** autonomous pipeline · **Scope:** all 10 installments, plan/, metadata
**Standards:** standards/AUDIT_PROMPT.md (S1–S4 protocol)

## 1. Scientific accuracy

Spot-checks across Parts 1–10 found the physics correct at the level claimed:

- Meissner vs perfect-conductor distinction correctly stated (Inst-01 §2.2.1).
- Flux quantum h/2e, London equations, BCS gap ratio 3.53, specific-heat jump 1.43, κ = λ/ξ > 1/√2, B_c3 = 1.695 B_c2 — all verified numerically/symbolically (Inst-03, 05).
- Worked example W.1 (Al λ_L ≈ 12.5 nm free-electron vs ~50 nm measured) correctly flags the ~4× discrepancy and its physical origin — good epistemic practice.
- W.3.1 (Al Δ₀ ≈ 0.178 meV), W.3.2 (Nb κ ≈ 1.03, B_c1 ≈ 0.1 T, B_c3 ≈ 0.68 T) recomputed — correct within rounding.
- Cuprate record handling is honest: ambient-pressure ~134–140 K stated with caution on "156 K" variants (Inst-02 §2.5.2).
- All room-T_c claims (LK-99, Dias–Silvera retracted, Lu–N–H disputed) correctly assigned Level E; hydrides correctly described as megabar-pressure, mechanism debated.
- Sr₂RuO₄ correctly presented as contested post-Pustogow 2019 (Level D).
- ³He-A vs ³He-B correctly distinguished (chiral p-wave vs BW); ⁴He condensate fraction ~10% correct; roton Δ_r ≈ 8.6 K correct; T_λ = 2.1768 K correct; ³He T_c ≈ 0.929 mK correct.
- UTe₂, nickelates, TBG, FFLO, PDW, odd-frequency all at honest Level C/D/E.

**Finding A1 (minor):** Inst-02 §2.5.2 says ambient-pressure cuprate record "remains in the 130–140 K range" — acceptable but should note Hg-1223 ambient ~134 K (Schilling) and that some sources quote ~140–156 K under pressure; wording already hedges. No correction needed.

## 2. Mathematical validity

- GL free energy, London equations, BCS/Eliashberg equations, Josephson relations, RCSJ, BTK, BKT RG equations — all written correctly.
- Equation catalog (Inst-03 §5.7) includes validity/approximation flags — good.
- W.1 contains an honest (if slightly awkward) unit-check discussion of the SI/Gaussian bookkeeping subtlety; flagged Level C — acceptable.
- No fabricated equations found; all reduce to standard forms in Tinkham/de Gennes/Schrieffer.

**Finding A2 (minor):** Inst-03 Eq. 4.9 writes λ_GL with (2e)²|ψ₀|² — consistent with the 2e Cooper-pair charge convention used throughout; internally consistent. No error.

## 3. Coverage vs TOC

All 15 TOC parts and all enumerated subsections (§§1.1–15) are present across Inst-01–10. Verified by section-number grep — every TOC leaf has a corresponding heading. Boundary phenomena (§7.9) correctly treated as pointers. Equation/symbol/glossary/data tables present in Inst-10.

**Finding A3 (major):** Total word count is ~37,450 — below the ~50k completeness floor and far below the 80k target. Installments 03–09 are substantially thinner than planned (Inst-08 at 1,833 words covers all of Part 9 in survey form). Coverage is complete but depth is uneven: Parts 1–3 and 7a are prose-rich; Parts 4–6, 9–10 are adequate survey level but under-expanded relative to the allocation table.

## 4. Source verification

- All citations use [D29-Bnn] keys present in plan/BIBLIOGRAPHY.md — spot-verified ~40 keys; no invented keys or DOIs found.
- Flagged entries ([D29-B19], [D29-B43], [D29-B70], [D29-B79], [D29-B102], [D29-B104], [D29-B106], [D29-B108], [D29-B119], [D29-B122], [D29-B124], [D29-B131], [D29-B132], [D29-B134], [D29-B139], [D29-B151], [D29-B160], [D29-B164], [D29-B184], [D29-B186], [D29-B187], [D29-B189], [D29-B190], [D29-B192]) appear only in flagged/cautious contexts — verified.
- Bibliography gaps honestly noted in Inst-10 §15 (Onsager 1949, Saint-James–de Gennes 1964, Berezinskii original, Kosterlitz RG) — cited via containing monographs.

**Finding A4 (minor):** Inst-02 cites [D29-B104] (Landau two-fluid papers, flagged) and [D29-B108] (Osheroff discovery, flagged) — used appropriately as historical narrative with flag markers. Acceptable.

## 5. Omissions

- §2.3.4 Eliashberg/Abrikosov subsections in Inst-02 are compressed relative to TOC detail (Allen–Dynes, McMillan covered; tunneling inversion covered). Acceptable.
- Part 13 glossary (~300 terms planned) delivered ~50 terms; equation/symbol indices are tables rather than exhaustive lists. Within reason for survey-level archive but noted.
- No dedicated section on "second sound in superconductors" misconception beyond §3.8 item 18 — covered.

**Finding A5 (minor):** Part 13.1 glossary is ~50 entries vs ~300 planned — a coverage gap, not an error.

## 6. Recommendations

1. **R1 (major):** Expand Installments 03–09 to reach ≥50k total words — priority: Part 4–5 mathematical detail (worked examples for GL vortex, Josephson RCSJ, BKT), Part 6 unconventional-mechanism depth, Part 9 applications engineering detail. Alternatively formally re-scope target to ~40k with justification.
2. **R2 (minor):** Extend Part 13 glossary toward ~150–300 entries in a future expansion pass.
3. **R3 (minor):** Add worked example for flux quantization/fluxoid and for Ambegaokar–Baratoff I_cR_n — currently only 3 worked examples exist (W.1, W.3.1, W.3.2).

## 7. Disposition

- A1, A2, A4, A5: accepted as-is (minor, no errata required).
- A3: **major, unresolved** — prose complete but under-length; cannot be fixed by errata (S4 protocol forbids silent rewriting; expansion requires new content). Status: **audited_with_flags** with residual note R1.

**ERRATA-01 created** for bookkeeping corrections only (see installments/PHYS-D29-ERRATA-01.md).
