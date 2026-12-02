---
title: "PHYS-D22 PARTICLE PHYSICS — RE-AUDIT OF ERRATA"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/audit/PHYS-D22_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Auditor:** independent re-audit pass · **Scope:** `installments/PHYS-D22-ERRATA-01.md` (ERR-01–ERR-15 covering audit findings F-1–F-15), `audit/PHYS-D22_AUDIT.md`, `00_metadata.json`, `standards/AUDIT_PROMPT.md`, spot-checks of every installment location cited by the errata, and independent re-derivation of all corrected physics."
---
# PHYS-D22 PARTICLE PHYSICS — RE-AUDIT OF ERRATA

**Re-audit date:** 2026-11-24 · **Auditor:** independent re-audit pass · **Scope:** `installments/PHYS-D22-ERRATA-01.md` (ERR-01–ERR-15 covering audit findings F-1–F-15), `audit/PHYS-D22_AUDIT.md`, `00_metadata.json`, `standards/AUDIT_PROMPT.md`, spot-checks of every installment location cited by the errata, and independent re-derivation of all corrected physics.

**Verdict: COMPLETE AUDITED.** All 15 errata entries are correctly dispositioned. All four MAJOR items are fixed in the authoritative errata layer (STANDARDS_ADDENDUM S4: audited prose is not silently rewritten — the dated errata supersedes printed text, and the original errors were confirmed still present where cited). All corrected numbers were independently re-derived and match. F-9/F-15 are coverage errata explicitly deferred to a future density installment or explicit waiver — they are MODERATE/MINOR, not CRITICAL/MAJOR, and do not block promotion per `standards/AUDIT_PROMPT.md`. No new CRITICAL, MAJOR, or MODERATE equation-level issues found in the corrections themselves.

---

## A. Per-errata disposition

| # | Severity | Disposition | Verification performed |
|---|----------|-------------|------------------------|
| ERR-01 (F-1) | MAJOR | **RESOLVED** | Re-derived: 1 fb = 10⁻¹⁵ b = 10⁻¹² mb → 10 fb = **10⁻¹¹ mb** ✓; σ = 10⁻¹¹/0.38938 = **2.568×10⁻¹¹ GeV⁻²** ✓; N = σL = **10 events/fb⁻¹** ✓. Original wrong text confirmed at Inst-10 line 89 and continuity record lines 239–242 — correctly superseded, not silently edited. `00_metadata.json` equations entry already carries the corrected values. |
| ERR-02 (F-2) | MAJOR | **RESOLVED** | NuFIT-6.0 values re-verified against nu-fit.org primary tables (v60.tbl-parameters.pdf): IC24-with-SK-atm gives NO θ23=43.3° (+1.0/−0.8), sin²θ23=0.470, θ13=8.56°, δCP=212° (+26/−41); IO θ23=47.9°, sin²θ23=0.550, θ13=8.59°, δCP=274° (+22/−25); Δm²21=7.49×10⁻⁵ eV², Δm²3ℓ=+2.513/−2.484×10⁻³ eV²; Δχ²(IO−NO)=6.1 — **every entry in the errata table matches the primary source exactly**. IC19-without-SK-atm is explicitly named and forbidden as a mixing variant ✓. Original inconsistent snapshots confirmed at Inst-03 line 284, Inst-04 line 308, Inst-05 line 252 (δCP≈−90°, θ23 45–49°), Inst-06 line ~194, Inst-10 line 117 (sin²θ23≈0.55 unlabeled, stale Δm² values — also covered by the errata's stale-splitting note). Inst-10's own Δm²21≈7.53e-5/Δm²3ℓ≈2.45e-3 values are NuFIT-5-era and are corrected by ERR-02's table — a slightly broader fix than the audit listed, correctly scoped. |
| ERR-03 (F-3) | MAJOR | **RESOLVED** | Re-derived: vertex −im_f/v = −iy_f/√2; corrected Γ = N_c m_H(m_f/v)²(1−4m_f²/m_H²)^{3/2}/(8π). With N_c=3, m_H=125.1, m_b(m_H)=2.7, v=246: Γ = 3×125.1×(2.7/246)²/(8π)×0.9972 ≈ **1.80×10⁻³ GeV ≈ 1.8 MeV** ✓. Original 3.6 MeV formula confirmed at Inst-06 line 170; 4.3 MeV continuity value at line 313 explained correctly (pole mass 4.18 GeV with same factor-2 error). Convention note (§7.4.2 "y_f=m_f/v" = vertex coupling) is accurate. |
| ERR-04 (F-4) | MAJOR | **RESOLVED** | Scheme statement correct: sin²θ_W^MS-bar(M_Z)=0.23122 ≠ on-shell sin²θ_W^OS=1−M_W²/M_Z²≈0.22336; effective-leptonic sin²θ_W^eff≈0.23153 is a third quantity. Re-derived on-shell tree estimate: 91.1876×√(1−0.22336)=91.1876×0.88127≈**80.36 GeV** ✓ — matches SM fit, leaving the real M_W tension (not a formula error) as the residual. Original scheme-mixed worked example confirmed at Inst-04 line 241. |
| ERR-05 (F-5) | MODERATE | **RESOLVED** | Re-derived: λ = 1/(nσ) = 1/((3.3×10²³)(0.7×10⁻³⁸)) ≈ **4.3×10¹⁴ cm ≈ 4.3×10⁹ km** ✓. Original "10⁹ cm ≈ 10⁴ km" confirmed at Inst-07 line 304; errata's ~5-orders-of-magnitude correction and E_ν⁻¹ scaling note are right. |
| ERR-06 (F-6) | MODERATE | **RESOLVED** | Re-derived under V=−μ²Φ†Φ+λ(Φ†Φ)², ⟨Φ†Φ⟩=v²/2: expansion gives λv·h³ + (λ/4)h⁴ → λ_hhh=6λv=3m_H²/v. With λ=m_H²/(2v²)≈0.1293, 6λv≈**190.9 GeV** ✓; quartic vertex −i6λ unchanged. Original "λ_{hhh}=3λv" confirmed at Inst-06 line 162. Convention note correctly distinguishes coupling vs vertex. |
| ERR-07 (F-7) | MODERATE | **RESOLVED** | Algebra verified: μ²=λv² → m_h²=2λv²=**+2μ²** under the stated V=−μ²Φ†Φ+λ(Φ†Φ)² convention; the printed "−2μ²" (Inst-04 line 156) was a sign slip. The errata's handling of Inst-09's opposite-sign convention (+μ² with μ²<0) is correct and prevents convention mixing. |
| ERR-08 (F-8) | MODERATE | **RESOLVED** | Re-derived exposure: (7.5×10³³)(6.3×10⁸ s)(0.5)/2.3 ≈ **1.03×10⁴² s** ≈ 3.2×10³⁴ yr ✓. Original garbled "10³⁴ s·(1 yr/3.15e7 s)≈3×10²⁶ yr" confirmed at Inst-08 line ~189; errata's clean unit chain is correct and preserves the order-of-magnitude conclusion. |
| ERR-09 (F-9) | MODERATE | **DEFERRED — documented** | Coverage erratum, not a number fix. Correctly states Part 13 is a *representative* archive (sampled glossary ~50/~250 terms; no full decay-mode column; 6-row BR table) and requires either a future density installment (ERRATA-02/DENSITY-01) or explicit TOC re-scope — "not silently waived." Spot-checked Inst-10 §§13.1/13.3/13.6: the "sampled"/"representative"/"context only" qualifiers are indeed present and controlling. MODERATE coverage does not block `complete_audited` per AUDIT_PROMPT §final rule. |
| ERR-10 (F-10) | MODERATE | **RESOLVED** | KATRIN 90% CL bound: **m_β<0.45 eV** confirmed correct for the current-generation result; 0.8 eV entries confirmed at Inst-02 lines 177–179 and Inst-10 line 109; Inst-03 line 284 already carries 0.45 eV. Errata's "identify as superseded/conservative" instruction is the right harmonization. |
| ERR-11 (F-11) | MINOR | **RESOLVED** | Re-derived: f_cross = n_b·f_rev = 2800×1.12×10⁴ ≈ **3.1×10⁷ s⁻¹**; μ = (2×10³⁴)(7.8×10⁻²⁶)/3.1×10⁷ ≈ **50** ✓. Original inconsistency (4×10⁷ stated vs 3×10⁷ used) confirmed at Inst-07 lines 99–101; errata's harmonized canonical range μ≈40–50 is right. |
| ERR-12 (F-12) | MINOR | **RESOLVED** | Corrected constants verified against PDG-2024/NuFIT-era values: m_H=125.20±0.11 GeV ✓; Γ_Z=2.4955±0.0023 GeV ✓; CDF M_W=80.4335±0.0094 GeV ✓. Original stale values confirmed: Inst-06 line 130 (Γ_Z=2.4952), Inst-09 line 155 (±0.0099), Inst-06 lines 146/168/174 (125.1). sin²θ_eff≈0.23153/ρ≈1.0004 flagged fit-dependent — retained-flag disposition correct. |
| ERR-13 (F-13) | MINOR | **RESOLVED** | All canonical counts re-verified by `wc -w` this pass: Inst-01 6,985; Inst-02 8,559; Inst-03 6,977; Inst-04 7,195; Inst-05 8,097; Inst-06 7,342; Inst-07 8,473; Inst-08 8,114; Inst-09 3,993; Inst-10 3,228; Inst-11 2,513 — total **71,476** ✓. Every number in ERR-13 matches exactly. Original defects confirmed: Inst-05 header "PENDING wc -w VERIFICATION" (line 14), Inst-07 line 379 "ln(1+s/μ)" typo (corrected text at line 244 is right; the continuity record is wrong). |
| ERR-14 (F-14) | MINOR | **RESOLVED** | K2K (KEK→SK, ~250 km, 1999–2004, first long-baseline oscillation) and OPERA (CNGS, CERN→Gran Sasso, ~730 km, ν_μ→ν_τ appearance) are correctly described. The 10⁻⁴⁴ cm² cross section is correctly re-scoped to MeV energies (~10⁻³⁸ cm²/nucleon at GeV). |
| ERR-15 (F-15) | MINOR | **DEFERRED — documented** | Topical coverage erratum: proton spin structure/EMC crisis, NLO-NNLO methodology, event generators (Pythia/Herwig/SHERPA), diffractive/two-photon DIS, heavy-ion depth. Correctly requires a commissioned density installment or explicit waiver — not silently resolved. MINOR severity; non-blocking. Highest-priority additions correctly identified (spin crisis, pQCD/event generators). |

## B. Re-verification of the four MAJOR items (independent physics check)

1. **F-1 unit conversion.** (ℏc)² = 0.38938 mb·GeV²; 1 fb = 10⁻¹⁵ b; 1 b = 10³ mb → 10 fb = 10⁻¹¹ mb → σ = 2.568×10⁻¹¹ GeV⁻² → N = 10 events/fb⁻¹. **Errata correct; original 10³ error confirmed in Inst-10 prose + continuity record.**
2. **F-2 PMNS snapshot.** Canonical snapshot = NuFIT-6.0 **IC24-with-SK-atm**, verified cell-by-cell against the primary nu-fit.org parameter table (all 14 entries match). IC19-without-SK-atm variant explicitly prohibited from mixing. Inst-10's stale Δm² values also caught and corrected beyond the audit's minimum ask. **Errata correct.**
3. **F-3 H→bb̄ width.** Vertex −im_f/v (not −iy_f); tree width 1.8 MeV with running mass m_b(m_H)≈2.7 GeV; 3.6 MeV original was factor-2 high; 4.3 MeV continuity value explained as pole-mass misuse. **Errata correct.**
4. **F-4 W-mass scheme.** sin²θ_W=0.23122 is MS-bar; on-shell 0.22336 gives M_W^tree≈80.36 GeV — scheme statement now required by the errata. **Errata correct.**

## C. Residual items (documented, non-blocking)

1. **F-9 / ERR-09** — Part-13 archive depth remains representative-not-complete; explicit qualifiers ("sampled," "representative," "context only") in Inst-10 are controlling. Remediation = future density installment or TOC re-scope. **MODERATE coverage gap — documented, does not block `complete_audited`.**
2. **F-15 / ERR-15** — topical omissions (proton spin crisis, pQCD/event-generator methodology, diffractive DIS, heavy-ion depth). **MINOR — documented; future density installment or explicit waiver required.**
3. **Superseded-prose residue** — original errors remain printed in Inst-01–11 prose and continuity records by design (S4 dated-errata convention). This is expected; the errata layer is authoritative. Cosmetic record-keeping items (Inst-05 "PENDING" header, Inst-07 "ln(1+s/μ)", off-by-one cumulative counts) are corrected in ERR-13's canonical table.
4. Word count remains 71,476/80,000 (89%) — assessed in the first audit as acceptable density-over-length; unchanged.

## D. Final readiness assessment

- **Scientific accuracy:** all MAJOR and MODERATE equation-level errors corrected and independently re-verified; PMNS table verified against primary NuFIT-6.0 source.
- **Mathematical integrity:** all corrected derivations re-derived cleanly (fb conversion, H→ff width, Higgs self-couplings, neutrino mfp, W-mass schemes, exposure bookkeeping).
- **Coverage:** unchanged from first audit; F-9/F-15 remain documented open coverage items.
- **Sources:** NuFIT-6.0 (B59) re-verified against nu-fit.org primary tables; PDG-2024 constants (B47/B60) consistent.
- **Recommendation:** **`complete_audited`.** Status promoted in `00_metadata.json` 2026-11-24. F-9/F-15 should be revisited at the next density installment (`PHYS-D22-ERRATA-02.md` or `PHYS-D22-DENSITY-01.md`) or explicitly waived in the audit record at that time.
