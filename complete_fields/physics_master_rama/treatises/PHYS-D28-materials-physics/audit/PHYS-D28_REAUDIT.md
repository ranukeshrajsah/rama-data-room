---
title: "PHYS-D28 MATERIALS PHYSICS — RE-AUDIT (POST-ERRATA)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/audit/PHYS-D28_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (re-audit of errata application) · **Scope:** `installments/PHYS-D28-ERRATA-01.md` (ERR-01…ERR-18), spot-checks of the affected sections in `PHYS-D28-Inst-01/02/03/04/05/06/07/08.md`, `00_metadata.json`, prior `audit/PHYS-D28_AUDIT.md`."
method: "each errata entry's quoted \"original claim\" was verified verbatim against the installment prose; each correction's physics/arithmetic was independently re-derived; metadata fields carrying corrections (LiCoO₂ capacity, TBC flux, λ attribution flag) were checked; word counts re-run with `wc -w`."
---
# PHYS-D28 MATERIALS PHYSICS — RE-AUDIT (POST-ERRATA)

**Re-audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (re-audit of errata application) · **Scope:** `installments/PHYS-D28-ERRATA-01.md` (ERR-01…ERR-18), spot-checks of the affected sections in `PHYS-D28-Inst-01/02/03/04/05/06/07/08.md`, `00_metadata.json`, prior `audit/PHYS-D28_AUDIT.md`.

**Method:** each errata entry's quoted "original claim" was verified verbatim against the installment prose; each correction's physics/arithmetic was independently re-derived; metadata fields carrying corrections (LiCoO₂ capacity, TBC flux, λ attribution flag) were checked; word counts re-run with `wc -w`.

---

## 1. Errata disposition verification

All 18 entries are present, dated (2026-11-24), and follow the required format (original claim vs correction vs evidence vs severity). Original-claim quotes were spot-verified verbatim:

| Errata | Audit ref | Original claim verified? | Correction sound? | Verdict |
|--------|-----------|--------------------------|-------------------|---------|
| ERR-01 | A1/E1 MODERATE | ✓ Inst-03:613 "~5.65 wt% Cu at 548 °C" | ✓ ~33 wt% Cu eutectic liquid; 5.65 wt% = α solvus. Al–Cu diagram correct (Massalski B37) | RESOLVED |
| ERR-02 | B1/E2 MODERATE | ✓ Inst-04:139 both formulas verbatim | ✓ N=4 counterexample (−0.293 vs +0.414) correct; polyhedral derivation + retained table correct (octahedral √2−1 = 0.414 ✓) | RESOLVED |
| ERR-03 | A2/E3 MODERATE | ✓ Inst-07:186–187 "96,485/0.351936 ≈ 274 Ah/kg" + wrong unit-check sentence | ✓ Q[mAh/g] = F/(3.6·M[g/mol]) = 273.9 mAh/g; ÷3600-with-kg/mol equivalent also correct | RESOLVED |
| ERR-04 | A3/E4 MODERATE | ✓ Inst-07:347 "5.0×10⁶ W/m² = 0.5 MW/m²" | ✓ 5.0×10⁶ W/m² = 5.0 MW/m² | RESOLVED |
| ERR-05 | A4/E5 | ✓ Inst-02:1346 "7090 MPa" | ✓ 70 + 0.71×7071 ≈ 5,090 MPa | RESOLVED |
| ERR-06 | B3/E6 | ✓ Inst-08:551 E13 "Δτ ∝ c^{2/3} (Fleischer/Labusch)" | ✓ c^{1/2} is the Fleischer weak-obstacle form per §5.8; index conflation correctly identified | RESOLVED |
| ERR-07 | B4 | ✓ three ν_e renderings confirmed | ✓ clarifying note (ν_e ≡ (1−2/f)ν) correct | RESOLVED |
| ERR-08 | B5 | ✓ E40 "form" hedge confirmed | ✓ correctly dispositioned as schematic, not exact | RESOLVED (flag only) |
| ERR-09 | A6/E7 | ✓ Inst-06:470 "(1946)" | ✓ canonical cite Trans. AIME 171 (1947) 130–142 | RESOLVED |
| ERR-10 | A5/E8 | ✓ Inst-08:781 "~1200 BCE: Damascus/wootz steel"; Inst-01:451 "~300 BCE" correct | ✓ dating conflation correctly diagnosed; corrected timeline text sound | RESOLVED |
| ERR-11 | E11 | ✓ placeholders were present | ✓ Inst-05 header (line 14) and footer (line ~756) now read 6,197 with dated annotation; only file touched, metadata-field-only fix | RESOLVED |
| ERR-12 | B2/E12 | ✓ Inst-03:201–202 parenthetical verbatim | ✓ F = C−P+2 / C−P+1 (fixed P) / C−P (fixed T,P) — correct counting | RESOLVED |
| ERR-13 | A9 | ✓ SpringerMaterials/ASM "—" keys confirmed | ✓ correctly dispositioned as consistency note, no factual error | RESOLVED (note) |
| ERR-14 | A7/E13 | ✓ Inst-01:226 "~10²⁰"; Inst-02:535 "~10²⁰…[B13; Level A]" | ✓ C(104,4) ≈ 4.6×10⁶ at 1 at.%; ~4×10¹⁰ at 0.1 at.% — combinatorics correct; "Level A" flag rightly downgraded | RESOLVED |
| ERR-15 | A8/E9 | ✓ Inst-08:728 diamond-cubic row verbatim | ✓ corrected row (a≈3.567 Å belongs to C; Si 5.431 Å, Ge 5.658 Å) correct | RESOLVED |
| ERR-16 | E10 | ✓ Inst-07:524–525 λ = D_T/(u·ΔT) as "Takeuchi–Inoue"; Inst-08:577 E39; metadata echo | ✓ correct diagnosis: canonical T–I screens are δ/Δr, ΔH_mix, ΔS_mix/Ω; λ flagged **Level D, attribution UNVERIFIED** | RESOLVED (flag applied) |
| ERR-17 | E14 | n/a | ✓ correctly recorded as OPTIONAL, not executed | RECORDED |
| ERR-18 | E15 | n/a | ✓ correctly recorded as OPTIONAL expansion recommendation | RECORDED |

Section-3 "no correction needed" table (A10, B6, B7, 12 verified worked examples, citation-key check) is consistent with the audit's own verdicts — no action required.

## 2. The four MODERATE items — final check

- **E1 (Al–Cu eutectic):** corrected value ~33 wt% Cu liquid at 548 °C is the standard assessed value; the distinction liquid-composition vs α-solvus (5.65 wt%) is correctly drawn. Scheil arithmetic unaffected (re-verified: 4×0.5^(−0.83) ≈ 7.1 wt%). **RESOLVED.**
- **E2 (radius-ratio):** errata correctly removes the non-equivalent formulas, gives the right polyhedral derivation, and retains the correct table; MgO worked example (0.514 → octahedral) unaffected. **RESOLVED.**
- **E3 (LiCoO₂ capacity):** `00_metadata.json` equations entry now reads "Q[mAh/g] = F/(3.6·M[g/mol]) … M=97.871 g/mol → ~273.9 mAh/g ≈ 273.9 Ah/kg (unit-checked per ERRATA-01 ERR-03)" — dimensionally correct. Inst-08 §13.12 pointer ("Q = F/(3.6M)") is adequately covered by ERR-03's explicit note that M must be in g/mol. **RESOLVED.**
- **E4 (TBC flux):** metadata entry "~5.0 MW/m²" correct; Inst-07 §9.6 header summary already said 5.0 MW/m² — only the worked-example conversion line was wrong. **RESOLVED.**

## 3. Specific flags requested

- **ERR-16 (Takeuchi–Inoue λ):** correctly flagged. Metadata equations entry now carries "λ = D_T/(uΔT) attribution UNVERIFIED — see ERRATA-01 ERR-16 (Level D pending check vs B39)". The parameter remains in Inst-07 §10.3 prose and Inst-08 E39 — acceptable per the errata's own convention (prose preserved, errata authoritative, Level D). Follow-up against B39 remains open but is non-blocking.
- **ERR-10 (wootz/Damascus dating):** correctly dispositioned — Inst-01 §2.1 prose (~300 BCE ingots) was right; Inst-08 §13.8 timeline (~1200 BCE) was the error; corrected timeline text supplied.
- **ERR-11 (Inst-05 word-count):** applied correctly — header line 14 and footer both read 6,197 with dated ERR-11 annotation. `wc -w` now returns 6,209 because the annotation text itself added ~12 words; the recorded count is the pre-annotation value and is consistent with `00_metadata.json` `word_count_verified`. Trivial self-reference, INFO only. Inst-07 (header 7,600 vs actual 7,151) and Inst-08 (~7,500 vs 9,925) stale headers were disclosed in ERR-11's note and are not regressions.

## 4. Residual issues

- **INFO:** Inst-05 `wc -w` = 6,209 vs recorded 6,197 (annotation words; see above).
- **INFO:** ERR-16 λ verification against B39 still pending — tracked as Level D, explicitly non-blocking.
- **OPTIONAL (not executed, correctly recorded):** ERR-17 bibliography additions (B54+), ERR-18 Part-3/Part-8 expansion installments.
- No CRITICAL, MAJOR, or MODERATE residuals. No new errors introduced by the errata itself.

## 5. Verdict

All audit findings E1–E15 plus MINOR items A4–A9 and B1–B5 are correctly dispositioned; the four MODERATE items are resolved with sound corrections and evidence; the λ-attribution, wootz-dating, and word-count items are handled per the stated conventions. Per `standards/AUDIT_PROMPT.md` ("update status to `complete_audited` only when CRITICAL and MAJOR issues are resolved or explicitly waived" — there were none, and all MODERATEs are now resolved), the treatise is promoted to **complete_audited**. The optional ERR-17/ERR-18 items remain available as future enhancement installments and do not gate status.

`00_metadata.json` status updated: `errata_applied_ready_for_reaudit` → `complete_audited`; `last_revised` → 2026-11-24 (re-audit).
