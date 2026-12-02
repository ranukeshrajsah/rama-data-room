---
title: "PHYS-D38 BIOPHYSICS — RE-AUDIT OF ERRATA DISPOSITIONS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/audit/PHYS-D38_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-25
re_audit_date: "2026-11-25 · **Re-auditor:** independent pass over `installments/PHYS-D38-ERRATA-01.md` dispositions"
inputs: "`audit/PHYS-D38_AUDIT.md` (§F ERRATA table, §G readiness), `installments/PHYS-D38-ERRATA-01.md`, `standards/AUDIT_PROMPT.md`, `standards/STANDARDS_ADDENDUM.md` S4, `00_metadata.json`, `plan/BIBLIOGRAPHY.md` B123, and spot-checks of the affected installment sections."
---
# PHYS-D38 BIOPHYSICS — RE-AUDIT OF ERRATA DISPOSITIONS

**Re-audit date:** 2026-11-25 · **Re-auditor:** independent pass over `installments/PHYS-D38-ERRATA-01.md` dispositions
**Inputs:** `audit/PHYS-D38_AUDIT.md` (§F ERRATA table, §G readiness), `installments/PHYS-D38-ERRATA-01.md`, `standards/AUDIT_PROMPT.md`, `standards/STANDARDS_ADDENDUM.md` S4, `00_metadata.json`, `plan/BIBLIOGRAPHY.md` B123, and spot-checks of the affected installment sections.

---

## Verdict: **RESOLVED — status promoted to `complete_audited`**

All eight errata entries are correctly dispositioned. The single MAJOR finding (ERR-1) is resolved by a dated errata installment whose corrected derivation was independently re-verified below; ERR-7 is formally waived with adequate justification; ERR-8 is verified against the publisher record. Per AUDIT_PROMPT ("complete_audited only when CRITICAL and MAJOR issues are resolved or explicitly waived with justification"), the treatise qualifies.

## Per-erratum verification

| ID | Disposition claimed | Re-audit result |
|---|---|---|
| ERR-1 (MAJOR) | Corrected values documented in ERRATA-01; Inst-09 prose unchanged per S4 | **VERIFIED.** Independent re-derivation: (F+a)(v+b)=(F₀+a)b=250×0.125=31.25 N·m/s → F(v)=31.25/(v+0.125)−50. At v=b=0.125: F=75 N (not 100), P=9.375 W. dP/dv=0 → (v+b)²=0.078125 → **v*≈0.1545 m/s, F*≈61.9 N, P_max≈9.56 W**; F*/F₀≈0.31. Closed form v*=b(√((F₀+a)/a)−1) checks out (√5−1)×0.125=0.1545. Matches ERRATA-01 exactly. |
| ERR-2 (MINOR) | Correct value 2.58 kJ/mol documented | **VERIFIED.** N_A·k_B·310 K = 2.576 ≈ 2.58 kJ/mol. Inst-04 §5.1.1 line 245 still reads "2.66 kJ/mol" — pre-errata prose retained per S4 dated-note policy; correction is authoritative in ERRATA-01. Residual noted below. |
| ERR-3 (MINOR) | Remark reinterpreted; ~131 pN at r=1000 pN/s | **VERIFIED.** Bell–Evans with k_BT/x_b=4.11/0.1=41.1 pN, argument r·x_b/(k₀·k_BT)=100/4.11≈24.3 → F*≈41.1·ln(24.3)≈131 pN ✓. Inst-04 line 283 retains original "~10–30 pN" wording; ERRATA-01 supplies the corrected reading. |
| ERR-4 (MINOR) | LaTeX repaired in place in Inst-06 §6.1.1 | **VERIFIED.** Inst-06 now shows `$G(\boldsymbol{x})$` (line 76) and `$k_{\rm B}T$` throughout (lines 80, 82, 84, 90, 92, 116, 134, 140, 166); grep finds no residual `\nm B` or `boldsymbol{x}` fragments. In-place edit is documented in ERRATA-01 with dated note per S4. |
| ERR-5 (MINOR) | Absorbed-vs-incident photon wording corrected | **VERIFIED.** Hecht–Shlaer–Pirenne 1942 measured ~5–14% quantum efficiency → ~5–14 absorbed photons/rods; ~50–150 incident at cornea. Inst-10 §7.5.1 line 134 still says "~5–14 photons at the cornea" — pre-errata prose retained; ERRATA-01 is authoritative. |
| ERR-6 (MINOR) | Optional convention notes for WE-7/WE-11 | **ACCEPTED.** No correction required; notes recorded for future revision. WE-11 τ_R is correctly identified as the longest (p=1) Rouse mode; τ₁ differs by O(1) — cosmetic only. |
| ERR-7 (MODERATE) | Plant-biophysics gap formally waived | **WAIVER ACCEPTED.** Justification is sound: the domain mandate (physical mechanisms of life) is fully covered across 15 parts; plant phenomena instantiate already-covered mechanisms (osmotic/pressure, photochemistry, biomechanics, signal transduction); cross-domain homes exist in D09/D19/D20. Recorded as known limitation for a future expanded edition, consistent with audit §G. |
| ERR-8 (MINOR) | B123 DOI verified and corrected | **VERIFIED INDEPENDENTLY.** `plan/BIBLIOGRAPHY.md` B123 now reads doi:10.1111/j.1558-5646.1957.**tb02911.x** with a verification note. Web verification (doi.org resolution + Oxford Academic record, Evolution 11(4):398–411, 1957) confirms tb02911.x is the canonical DOI; the old tb02862.x does not resolve to this article. Inst-14 §15.3's stale flag is correctly left as historical record, superseded by the erratum. |

## Residuals (documented, non-blocking)

1. **Pre-errata prose retained in installments (S4-compliant).** ERR-1/2/3/5 corrections live only in `PHYS-D38-ERRATA-01.md`; the affected installment text still contains the original incorrect values:
   - `Inst-09.md` §7.3.9 WE-15 (line ~146): still asserts v_max=b, F=F₀/2=100 N, P_max=12.5 W, specific power 25 W/kg, η≈0.2. Also Inst-09 session-continuity note (line ~181) records "P_max≈12.5 W".
   - `Inst-04.md` line 245: "2.66 kJ/mol"; line 283: "~10–30 pN".
   - `Inst-10.md` line 134: "~5–14 photons at the cornea".
   This is the standard's intended mechanism (dated correction note rather than silent rewrite), but a reader of the installments alone will still encounter the wrong numbers. **Recommend applying ERR-1–ERR-5 as in-place corrections with dated notes at the next revision** (as was done for ERR-4).
2. **Metadata equation index** previously carried the stale "P_max~12.5 W" and "photons at the cornea" strings — corrected in `00_metadata.json` during this re-audit.
3. **Known limitations carried forward:** glossary ~90 vs ~200 terms; plant-biophysics waiver (ERR-7); quantum-biology reviews (Ritz/Engel) and prion-mechanism/MS-instrument bibliography keys remain unkeyed — all previously documented, unchanged.

## Final readiness assessment

- CRITICAL issues: none ever found. MAJOR (ERR-1): resolved with independently verified correct mathematics. MODERATE (ERR-7): explicitly waived with justification. All MINOR items: resolved or formally documented.
- Bibliography B01–B123 verified; B123 DOI now confirmed against the publisher.
- **Status promoted:** `audited_with_flags` → **`complete_audited`** in `00_metadata.json`.
