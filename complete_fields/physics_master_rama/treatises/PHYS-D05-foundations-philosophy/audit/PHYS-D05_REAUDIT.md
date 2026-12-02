---
title: "PHYS-D05 — RE-AUDIT OF ERRATA DISPOSITION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D05-foundations-philosophy/audit/PHYS-D05_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** verify disposition of `installments/PHYS-D05-ERRATA-01.md` (first-pass F-1–F-10) and `installments/PHYS-D05-ERRATA-02.md` (second-pass E-1..E-6 / E2-1..E2-5) against `audit/PHYS-D05_AUDIT.md`, `standards/AUDIT_PROMPT.md`, and `standards/STANDARDS_ADDENDUM.md` §S4."
verdict_up_front: "both errata documents are correctly dispositioned. All audit findings are either (a) corrected by authoritative dated notes/supplements (S4-compliant — installment prose intentionally unchanged), (b) registered as exact corrections for a future revision pass, or (c) already applied to `00_metadata.json`. One overlap tension (Poisson canonical-instance ruling) and two metadata/documentation hygiene items are documented below; none is content-bearing. **Recommended status: `complete_audited`** — a"
---
# PHYS-D05 — RE-AUDIT OF ERRATA DISPOSITION

**Date:** 2026-11-24 · **Scope:** verify disposition of `installments/PHYS-D05-ERRATA-01.md` (first-pass F-1–F-10) and `installments/PHYS-D05-ERRATA-02.md` (second-pass E-1..E-6 / E2-1..E2-5) against `audit/PHYS-D05_AUDIT.md`, `standards/AUDIT_PROMPT.md`, and `standards/STANDARDS_ADDENDUM.md` §S4.

**Verdict up front:** both errata documents are correctly dispositioned. All audit findings are either (a) corrected by authoritative dated notes/supplements (S4-compliant — installment prose intentionally unchanged), (b) registered as exact corrections for a future revision pass, or (c) already applied to `00_metadata.json`. One overlap tension (Poisson canonical-instance ruling) and two metadata/documentation hygiene items are documented below; none is content-bearing. **Recommended status: `complete_audited`** — applied to `00_metadata.json` this pass.

---

## 1. Second-pass items (audit §F E-1..E-6 ↔ ERRATA-02)

| Audit item | Errata ref | Verification | Result |
|---|---|---|---|
| E-1 strain/displacement units (A-1) | E2-1 | Inst-07 §8.1.2 line ~48 still reads "~10⁻¹⁹ strain sensitivity" — **unchanged by design**; ERRATA-02 supplies the authoritative dated correction "~10⁻¹⁹ m displacement (~10⁻²³ strain·Hz⁻¹/²)" with Level tag and D41 routing. Figures are correct (LIGO displacement ~1e-19 m, strain ~1e-23/√Hz). | RESOLVED (dated note authoritative pending revision-pass insertion) |
| E-2 IBE/abduction (C-1) | E2-2 | IBE confirmed absent from installments (only parenthetical at Inst-07 §10.7.4 line 391). Supplement paragraph covers Lipton 2004 / Harman 1965, loveliness-vs-independent-evidence trade-off, Peircean abduction, van Fraassen problem, and correctly subordinates IBE to Bayesian updating — philosophically sound. | RESOLVED as dated supplement; §-number insertion deferred per S4 |
| E-3 frequentist/5σ (C-2) | E2-3 | Supplement covers Neyman–Pearson α/β trade-off, p ≠ P(H₀) with ASA-2016 pointer, 5σ contingency, σ-vs-posterior synthesis, and ties to the 1919/OPERA cases. Accurate. | RESOLVED as dated supplement |
| E-4 duplication (C-4) | E2-4 | Dispositions table for all three repeated worked examples; arithmetic confirmed correct by audit §A.1. Economy-only issue. | RESOLVED as revision-pass dispositions — **see overlap note §3.1** |
| E-5 stray `{`, Poincaré date, g−2, header (A-3/A-4/A-5/A-2) | E2-5 | Verified each still present in prose, each with an exact registered correction: `{` at Inst-05 line 60 (delete); Poincaré 1905 at Inst-05 line 253 vs 1902 at Inst-02 lines 124/126/142/293 (annotate "1902 French; English tr. 1905"); "12 significant figures" at Inst-05 line 183 (Inst-06 line 67 already hedged "~10" — audit A-2's Inst-06 §6.6.1/§5.8.1 citation was slightly mislocated; only Inst-05 needs the fix, ERRATA-02 corrects this); Inst-06 header still 12,695 vs true `wc -w` 12,815. | RESOLVED as registered corrections |
| E-6 emergence Level + metadata | E2-5 items 7, 5, 6 | Inst-08 §13.2.2 line 476 still "Epistemic emergence … Level B" (registered → Level C, consistent with §12.3.1/§14.3). **Metadata verified applied:** `equations` = 13 worked-example entries (was `[]`); `concepts` = 122 strings, all unique (was 148 with 26 dupes). | Metadata RESOLVED; table-tag correction registered |

## 2. First-pass items (ERRATA-01 F-1–F-10)

| Item | Verification | Result |
|---|---|---|
| F-1 Poisson duplication → Inst-05 §6.4.3 canonical | Inst-04 §4.2.3 and Inst-05 §6.4.3 both present, arithmetic identical and correct. Canonical-instance ruling is explicit and reasonable (Inst-05 carries Jeffreys caveat, unit check, likelihood-principle link). | RESOLVED by ruling + cross-ref spec |
| F-2 Goodman/grue supplement | Paragraph is supplied as authoritative text attached to Inst-04 §4.2.4 with cross-ref from Inst-05 §6.4.4; correctly identifies the §6.4.4 "projectibility" misattribution (verified line 312 still reads "dissolved by projectibility") and supplies the contrapositive-equivalence correction. Bibliographic note honestly defers B130+ rather than fabricating a key. | RESOLVED as authoritative supplement + correction note |
| F-3 citation-mapping, 16 keys | Table verified: exactly 16 keys (B104–B107, B109–B110, B112–B113, B115–B116, B118–B119, B122–B123, B127–B128), each with installment § anchor and suggested `[D05-Bnn]` tag; correctly notes B31 false-positive and flags B60/B70 for next pass. Tag application deferred to dated patch pass — S4-compliant. | RESOLVED as authoritative mapping |
| F-4 Inst-04 header | Header line 14 still "FILLED AFTER MEASUREMENT"; true `wc -w` = 9,402 confirmed (matches metadata line 40). Correction registered. | RESOLVED (metadata already correct; header patch pending) |
| F-5 Inst-06 header | Header lines 13–14 still 12,695; `wc -w` = 12,815 confirmed. Same correction also registered in ERRATA-02 E2-5#4 — **consistent, no contradiction** (§3.2). | RESOLVED (registered twice, identically) |
| F-6 Boltzmann paraphrase | Corrected wording supplied; honest about "Do you believe in the Moon?" being popularization. | RESOLVED as dated correction |
| F-7 Lorentzian equivalence | Softened wording supplied, Level C retained; historically accurate (LET can be made predictively equivalent at cost of conspiracies). | RESOLVED as dated correction |
| F-8 typo + entropy constant | "Gestalt switch" space fix and R = 8.314 J/K harmonization specified; body already correct (verified Inst-06 §7.8.2). | RESOLVED as registered fixes |
| F-9 explanation-of-laws | Documented as subsumed under §6.9 family-of-accounts verdict — a legitimate documented-limitation disposition. | RESOLVED |
| F-10 stale gap note | Corrected status line specified for `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` lines 95–97. | RESOLVED (audit-side patch pending) |

## 3. ERRATA-01 ↔ ERRATA-02 overlap reconciliation

ERRATA-02 was authored before ERRATA-01 landed. Overlap check:

1. **Inst-06 header count** — appears in both (ERRATA-01 E-5, ERRATA-02 E2-5#4) with *identical* correction (12,695 → 12,815). No contradiction.
2. **Poisson worked example** — the one real tension. ERRATA-01 E-1 rules **Inst-05 §6.4.3 the canonical instance**; ERRATA-02 E2-4's table says "Keep Inst-04 (likelihood derivation); Inst-05 keeps only the posterior-odds restatement (~80 words)." Read literally, E2-4 would demote the canonical instance's fuller treatment. **Reconciliation ruling:** ERRATA-01 is authoritative for canonical-instance designation (it explicitly adjudicates the question E2-4 only addresses for economy). E2-4's row should be read as *compression guidance consistent with* ERRATA-01: Inst-04 §4.2.3 becomes the condensed preview, Inst-05 §6.4.3 remains canonical and retains its unique content (Jeffreys caveat, dimensional check, likelihood principle, posterior-odds interpretation) — "~80 words" should be read as "compress only the arithmetic restatement," not "remove the section." No content change is required now; a one-line clarifying note may be appended to ERRATA-02 at the next edit pass. **Not blocking.**
3. **Duplication scope** — ERRATA-01 F-1 covers only Poisson; ERRATA-02 E2-4 covers all three repeated examples (Kepler, drag, Poisson). Complementary, no gap.
4. **No other overlaps or contradictions found.** ERRATA-02 explicitly scopes itself to second-pass items and does not duplicate F-items.

## 4. Residual issues (all MINOR, non-blocking)

- **R-1 (MINOR):** ERRATA-01 cites authority "audit/PHYS-D05_AUDIT.md §F (ERRATA F-1–F-10)", but the current audit file's §F contains items **E-1..E-6** — no F-1..F-10 labels exist in it. The first-pass audit document appears to have been superseded/merged into the current consolidated audit. ERRATA-01's content is self-contained and every claim in it verified against installment text, so this is a provenance/documentation gap, not a correctness issue. Recommend either restoring the first-pass audit as `audit/PHYS-D05_AUDIT_PASS1.md` or adding a note to ERRATA-01 recording the supersession.
- **R-2 (MINOR):** `00_metadata.json` `errata` array lists only `installments/PHYS-D05-ERRATA-02.md`; ERRATA-01 appears only inside the `errata_status` string. **Fixed this pass:** both errata files now listed.
- **R-3 (MINOR, by design):** All prose-level corrections (E2-1..E2-5, F-4..F-8, citation tags, Goodman insertion, emergence-table Level) remain unapplied in installment prose — this is the mandated S4 "dated notes, no silent edits" posture. A future revision pass must insert them exactly as specified; re-audit of that pass should diff against both errata files, not re-derive corrections.
- **R-4 (MINOR):** ERRATA-01 F-3 citation tags and ERRATA-02 supplements reference `plan/BIBLIOGRAPHY.md` additions (Goodman 1955, Harman 1965, Lipton 2004, Neyman–Pearson 1933, Fisher, ASA 2016) deferred to "next gap-fill pass" — tracked, not yet in bibliography. Acceptable as documented deferral.

## 5. Final status decision

Per `standards/AUDIT_PROMPT.md`: *complete_audited* when CRITICAL and MAJOR issues are resolved or explicitly waived. The audit found **0 CRITICAL / 0 MAJOR**; all 3 MODERATE and all MINOR items are now dispositioned — MODERATE items by authoritative dated supplements/notes (in force under S4), MINOR items by exact registered corrections or metadata application. Residuals R-1..R-4 are documentation/hygiene items that do not affect scientific content.

**`00_metadata.json` status promoted: `audited_with_flags` → `complete_audited`** (2026-11-24), with the errata trail preserved in `errata`/`errata_status`/`known_limitations` and this reaudit as the closing artifact.

**Conditions carried forward (non-blocking):** revision pass to insert the dated corrections into installment prose and apply citation tags; bibliography gap-fill for the five deferred references; optional restoration/annotation of the first-pass audit document (R-1).
