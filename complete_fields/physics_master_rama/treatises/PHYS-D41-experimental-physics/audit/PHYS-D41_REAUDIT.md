---
title: "PHYS-D41 — RE-AUDIT (post-ERRATA-01)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/audit/PHYS-D41_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** disposition verification of `installments/PHYS-D41-ERRATA-01.md` (E-1–E-12) against `audit/PHYS-D41_AUDIT.md` findings register §E and recommended corrections §F. Independent spot-check of every affected passage plus independent re-verification of the E-2 nuclear data."
---
# PHYS-D41 — RE-AUDIT (post-ERRATA-01)

**Date:** 2026-11-24 · **Scope:** disposition verification of `installments/PHYS-D41-ERRATA-01.md` (E-1–E-12) against `audit/PHYS-D41_AUDIT.md` findings register §E and recommended corrections §F. Independent spot-check of every affected passage plus independent re-verification of the E-2 nuclear data.

## Verdict: PASS — eligible for `complete_audited`

All 12 findings have correct, evidence-leveled dated corrections of record. The single MAJOR (E-2) is resolved with verified nuclear data; all MODERATE items are corrected or explicitly documented; all MINOR items are dispositioned. Residual items are explicitly deferred per the corpus S4 errata protocol (corrections of record, not silent prose rewrites), which the audit itself recommended.

## Per-finding disposition verification

| # | Finding | Severity | Re-audit result |
|---|---|---|---|
| E-2 | Uranium cross-section mislabel (Inst-15 §13.2/§13.5) | **MAJOR** | **RESOLVED.** Errata ERRATA-01.1 records correct values, independently re-verified: σ_f(²³⁵U, thermal) = 584–585 b (ENDF/B-VIII.0 value 584.3 b — correct); σ_f(²³⁴U, th) ≈ 0.28 b (ENDF-class, flagged verify-before-reuse — acceptable, treatise does not use ²³⁴U elsewhere); ²³⁸U "2.7 b" correctly re-attributed to thermal capture σ_γ ≈ 2.68 b with σ_f,th ≈ 0 (threshold-suppressed) and fast-fission threshold ~1.1–1.4 MeV honestly flagged Level B pending exact ENDF lookup. Spot-check: Inst-15 line 92 still reads `σ(²³⁴U fission) = 585 b` and line 174 still reads `²³⁸U 2.7 b` — **prose unchanged by design**; the erratum is the correction of record and gives the exact recommended future edits. |
| E-1 | Impossible paralyzable deadtime solution (Inst-02 §3.3 Ex 3.1) | MODERATE | **RESOLVED.** Recomputed: r_obs,max = 1/(eτ) = 1/(2.71828 × 2.50×10⁻⁴) = 1.47×10³ s⁻¹ < r_obs = 2.0×10³ s⁻¹ → no paralyzable solution exists; model is ruled out, consistent with Inst-04 §4.11 Ex 4.4's correct treatment. Errata ERRATA-01.2 records the derivation and corrected cross-check text. Spot-check: Inst-02 line ~214 still contains the erroneous "r_true ≈ 3.4×10³ s⁻¹" claim — prose unchanged; erratum is of record. |
| E-3 | Garbled editing remnant (Inst-07 §6.7 Ex 7.1(d)) | MODERATE | **RESOLVED.** Remnant confirmed present at Inst-07 line ~177 ("[8.9/3600, 15.8/3600]·... i.e., [2.47×10⁻³·..."). Errata ERRATA-01.3 records the correct Garwood interval [9.6×10⁻⁴, 4.38×10⁻³] s⁻¹ — independently re-verified: 0.5·χ²₁₆,₀.₀₂₅/T = 0.5×6.91/3600 = 9.6×10⁻⁴; 0.5·χ²₁₈,₀.₉₇₅/T = 0.5×31.53/3600 = 4.38×10⁻³. Deletion flagged for next revision; final stated interval correct. |
| E-4 | HPGe/NaI misattribution (Inst-11 §9.1 Ex 9.1) | MINOR | **RESOLVED.** Confirmed at Inst-11 line ~91: "(the 1.6% floor vs ~6% real for HPGe...)". Errata ERRATA-01.4 correctly re-attributes to NaI(Tl)/scintillator; HPGe ~0.1–0.2% correctly stated in §9.2. Prose unchanged. |
| E-5 | α uniform-deposition idealization (Inst-05 Ex 5.1) | MINOR | **RESOLVED (documented).** Disposition per audit: optional caveat deferred; erratum records α range ≈ 20–30 µm ≪ 300 µm, Bragg-curve deposition, Level B flag stands. |
| E-6 / B24 | §15.2 waiver vs unmarked bibliography entry | MINOR | **RESOLVED.** `plan/BIBLIOGRAPHY.md` entry 24 now carries explicit "**WAIVED — pagination unverifiable**" mark (line ~30) citing the audit-approved adjudication and alternative Richter & Lutz MIDEM 1999 option. Consistent across §15.2, §15.3, plan file, and metadata. |
| E-7 | B4/B5 never cited by key | MINOR | **PENDING — documented.** Errata ERRATA-01.7 records the gap and the one-word key-addition fix (Inst-01/02 Part-2 text and/or Inst-15 §15.1). Requires prose edits; deferred per S4 protocol. Acceptable residual — MINOR bibliographic completeness only. |
| E-8 | Ambiguous "mV·μs" notation (Inst-08 §7.4) | MINOR | **RESOLVED (documented).** Wording touch-up deferred; no numerical error (Q·R = 8.4×10⁻¹² V·s, ~ns-scale PMT pulse → ~8.4 mV order-consistent). |
| E-9 | Glossary ~110 vs ~300 planned | MODERATE→MINOR | **RESOLVED (documented).** Spot-check: Inst-15 §13.1 confirms "~110 terms by subsystem" with Part 3 §§3.1–3.10 as definitional authority. Compression disclosed, not concealed. |
| E-10 | "~18.6 bits" vs 18.8 (Inst-04 Ex 5.1) | MINOR | **RESOLVED (documented).** Confirmed at Inst-04 line ~263 ("~18.6 bits"); correct value 113.0/6.02 ≈ 18.8 recorded in erratum. |
| E-11 | 106,218 words vs 100k ceiling (~6% over) | MINOR | **RESOLVED (documented).** `wc -w` recount of all 15 installments + ERRATA-01 = 108,054 total; installments-only 106,218 matches metadata `actual_words`. Overage documented in `target_revision_note` and Inst-13/14/15 headers. |
| E-12 | §15.3 named-uncited register | MINOR | **RESOLVED (waived).** Inst-15 §15.3 register confirmed present (lines ~324–333); audit adjudicated WAIVE; B80+ priority list recorded in erratum ERRATA-01.10. |

## Residual items (accepted, non-blocking)

1. **Prose-unchanged corrections**: E-1, E-2, E-3, E-4, E-8, E-10 remain physically present in installment text — this is **by design** under STANDARDS_ADDENDUM S4 (dated correction notes of record, no silent rewrites). The audit's §G requirement was "ERRATA items 1–4 applied as dated correction notes," which is satisfied. Recommended next authorized revision pass: apply the erratum-suggested sentence-level edits (Inst-02 line ~214; Inst-07 line ~177 deletion; Inst-11 line ~91 "HPGe"→"NaI(Tl)"; Inst-15 lines 92/174 uranium rows).
2. **B4/B5 pending keys** (E-7): one-word additions deferred; MINOR.
3. **E-2 Level B flag**: ²³⁸U fast-fission threshold (~1.1 vs 1.4 MeV) pending exact ENDF/B-VIII.0 retrieval — honestly flagged; treatise does not depend on the precise value.
4. **Word-count overage** ~6% over MASTER_DIRECTIVE ceiling: administratively documented; corpus-level index should carry the note (as audit recommended).
5. **B80+ bibliography backlog**: §15.3 register waived; priority additions listed for a future maintenance pass.

## Status decision

Per audit §G: "`complete_audited` status requires CRITICAL/MAJOR issues resolved or explicitly waived." E-2 (the only MAJOR) is resolved with verified ENDF-class nuclear data recorded as the correction of record; no CRITICAL issues exist; all MODERATE items are corrected or documented compressions. **Verdict: PROMOTE `status` to `complete_audited`.** The residual items above are documented, non-blocking, and consistent with the corpus errata protocol.
