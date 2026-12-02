---
title: "PHYS-D12 ELECTRODYNAMICS — ERRATA RE-AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/audit/PHYS-D12_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Scope:** `installments/PHYS-D12-ERRATA-01.md` (ERR-01–ERR-17) against `audit/PHYS-D12_AUDIT.md` findings F-1–F-17 / A-1–A-23 / C-1–C-5 · **Method:** independent recomputation of every corrected value, algebraic verification of every corrected formula, spot-check of affected installment sections and `plan/BIBLIOGRAPHY.md` B55–B60, and metadata cross-check."
convention_note: "installments Inst-01–10 are intentionally unedited; the errata is authoritative where they conflict (standards S4). Their original wrong values were confirmed still present in place (e.g., Inst-04 §5.3.2 swapped bracket, Inst-02 §2.4.2 ρ = 1.671×10⁻² m, Inst-08 §10.3.1 P = 1.3×10⁻⁴ W) — this is correct behavior, not a defect."
---
# PHYS-D12 ELECTRODYNAMICS — ERRATA RE-AUDIT

**Re-audit date:** 2026-11-24 · **Scope:** `installments/PHYS-D12-ERRATA-01.md` (ERR-01–ERR-17) against `audit/PHYS-D12_AUDIT.md` findings F-1–F-17 / A-1–A-23 / C-1–C-5 · **Method:** independent recomputation of every corrected value, algebraic verification of every corrected formula, spot-check of affected installment sections and `plan/BIBLIOGRAPHY.md` B55–B60, and metadata cross-check.

**Convention note:** installments Inst-01–10 are intentionally unedited; the errata is authoritative where they conflict (standards S4). Their original wrong values were confirmed still present in place (e.g., Inst-04 §5.3.2 swapped bracket, Inst-02 §2.4.2 ρ = 1.671×10⁻² m, Inst-08 §10.3.1 P = 1.3×10⁻⁴ W) — this is correct behavior, not a defect.

---

## A. Per-entry verdicts

| Entry | Audit item | Verdict | Verification |
|---|---|---|---|
| ERR-01 | A-1/F-1 CRITICAL — Liénard ∥/⊥ swap | **VERIFIED CORRECT** | Identity `a² − |v×a|²/c² = a² − β²a_⊥² = a_∥² + a_⊥²/γ²`, so `γ⁶·bracket = γ⁴(a²_⊥ + γ²a²_∥)` — confirmed symbolically and numerically. Corrected interpretation (perpendicular → γ⁴, parallel → γ⁶, linear radiates *more* at fixed |a|) is the standard result (Jackson §14.1, Griffiths §11.2) and now consistent with Inst-02 §2.3.3. Units: e²/ε₀ = J·m, a²/c³ = 1/(m·s) → J/s = W ✓ (see R-1 for a cosmetic slip in the errata's own bookkeeping). |
| ERR-02 | A-2/F-2 — c vs c³ | **VERIFIED CORRECT** | Inst-02 §2.3.3 line ~77 confirmed printing `6πε₀c`; Inst-05 Table 5.9-B Liénard row confirmed printing `6πε₀c` in both forms. Corrected c³ form is dimensionally W. |
| ERR-03 | A-3/F-3 — dP/dΩ, E_rad | **VERIFIED CORRECT** | c³-with-acceleration (or c-with-β̇) is the standard retarded result; (1−n·β)⁵ angular denominator and (1−n·β)³ field denominator match Eq. E12 which was already correct. |
| ERR-04 | A-5/F-4 — Larmor 5.7×10⁻²⁴ W | **VERIFIED** | Recomputed: e²a²/(6πε₀c³) = 2.567×10⁻⁸/4.497×10¹⁵ = **5.7×10⁻²⁴ W** for a = 10¹⁵ m/s² ✓. Rewritten interpretation (integrated orbital loss, not instantaneous power) is sound. |
| ERR-05 | A-4/F-5 — synchrotron ρ/ω_c/f_c/E_c | **VERIFIED** | Recomputed: ρ = 16.68 m, ω_c = 2.526×10¹⁹ rad/s, f_c = 4.02×10¹⁸ Hz, E_c = 2.664×10⁻¹⁵ J = **16.63 keV**; cross-check 0.665·E²·B = 16.6 keV ✓. All four corrected intermediates exact. |
| ERR-06 | A-6/F-6 — Inst-03 Larmor values | **VERIFIED** | Recomputed: P(9.81 m/s²) = 5.49×10⁻⁵² W ≈ **5.5×10⁻⁵²** ✓; P(10²²) = **5.7×10⁻¹⁰ W** ✓; P(9×10²²) = 4.6×10⁻⁸ W ✓. Corrected conclusion (classical loss is large → sharper instability argument) is right. |
| ERR-07 | A-7/F-7 — Rayleigh σ | **VERIFIED** | Recomputed (8π/3)k⁴a⁶|(m²−1)/(m²+2)|² = **9.3×10⁻¹⁷ m²**; ratio to πa² = 1.2×10⁻² ✓. |
| ERR-08 | A-8/F-8 — ε_c = 111 eV | **VERIFIED** | 1.779×10⁻¹⁷ J / 1.602×10⁻¹⁹ J/eV = **111 eV** (EUV) ✓; cross-check via E_c[keV] = 0.665·E²·B with B ≈ 0.167 T gives 0.111 keV ✓. |
| ERR-09 | A-9/F-9 — Inst-08 power/beam | **VERIFIED** | Recomputed P = (2/3)r_e m_e c³γ⁴/ρ² = **5.48×10⁻⁷ W/e⁻** ✓; flux-vs-population fix correct: N ≈ 6.24×10¹⁷ × 2.09×10⁻⁷ s ≈ 1.3×10¹¹ → P_tot ≈ **7.1×10⁴ W** ✓. |
| ERR-10 | A-10/F-10 — Schwinger I_S | **VERIFIED** | Recomputed I_S = ½cε₀E_S² = **2.32×10³³ W/m² = 2.32×10²⁹ W/cm²** with E_S = 1.32×10¹⁸ V/m ✓. Both installments harmonized to this value; "5–6 orders above lasers" ratio correct (2.3×10²⁹ vs ~10²³–10²⁴ W/cm²). |
| ERR-11 | A-11/F-11 — spectral-power canonical form | **VERIFIED — resolved with derivation** | Independent check: ∫₀^∞ x∫_x^∞ K_{5/3}(ξ)dξ dx = ½∫ξ²K_{5/3} = Γ(7/3)Γ(2/3) = 1.61227 ✓; normalization 9√3/8π × 1.61227 = 1.0000 exactly ✓; small-x ∝ x^{1/3}, large-x ∝ x^{1/2}e^{−x}, peak x ≈ 0.29 — all standard spectral-function properties. Expanded SI form re-derived from the boxed form via ω_c = (3/2)γ³c/ρ → prefactor √3e²γ/(8π²ε₀ρ) confirmed algebraically. Airy-equivalent coefficient 5.634 = 1/0.17751 verified (∫x∫Ai = Γ(7/3)... = 0.17751; 1/0.17751 = 5.634 ✓). Diagnosis that *both* printed forms were defective (Inst-04 missing 1/ρ-type factor → J·s not J; Inst-08 extra ω → over-integrates by ~(3π/2)γ³) is correct. |
| ERR-12 | A-12/F-12 — E14 bracket | **VERIFIED CORRECT** | |β×a|² = |v×a|²/c² exactly, so corrected bracket `[a² − |v×a|²/c²]` (or `[a² − |β×a|²]`) is dimensionally consistent and equals the original first-form physics. E14 in Inst-09 §13.2 line 222 confirmed defective as described; correction specified. |
| ERR-13 | A-13/F-13 — E20/E22/E26 | **VERIFIED CORRECT** | E20 garbled ellipsis confirmed at Inst-09 line 228; corrected `d²W/(dx dω) = (e²ω/4πε₀c²)(1 − 1/β²n²)` is the standard Frank–Tamm form and consistent with Inst-02 §2.4.3 integral. Schematic tags for E22/E26 appropriate. |
| ERR-14 | D/F-14 — B55–B60 citations | **VERIFIED — dispositioned** | All six bibliography entries confirmed real and correctly described in `plan/BIBLIOGRAPHY.md` lines 78–83 (Ampère 1826, Biot–Savart 1820, Neumann 1845, Weber–Kohlrausch 1856, Michelson–Morley 1887, Heaviside 1888 *The Electrician*). Errata citation-mapping table gives drop-in bracketed citations per passage — satisfies the audit's "citations or written waiver" requirement. Prose-level insertion remains optional future work (see R-3). |
| ERR-15 | C-1/F-15 — grating coverage | **VERIFIED — dispositioned** | Coverage note added; grating equation d(sinθ_m − sinθ_i) = mλ and blazing/Wood-anomaly/RCAW pointers are accurate. C-2 (§9.1 receiving-antenna thinness) explicitly accepted as scope — reasonable. |
| ERR-16 | A-14–A-23, C-4/F-16 — minor bundle | **VERIFIED — all 11 items dispositioned** | Spot-verified: eE/m_e = **1.76×10²²** m/s² ✓ (Inst-08 line 69 confirmed 10¹⁹); form-factor half-max λ = 2πσ_z/√ln2 = **7.55σ_z** ✓ (Inst-07 line 81 confirmed 5.3σ_z); Inst-06 "(something)" placeholder, "§63" dangling ref, "lengthening" error all confirmed present as described; "ten orders"→"5–6 orders" consistent with ERR-10; R_rad flag verified — see below. |
| ERR-17 | C-5/F-17 — Figures 14.1/14.2 | **VERIFIED — deferred with justification** | Rendering-pipeline decision, not a scientific correction; textual descriptions verified accurate in original audit. Flag preserved. |

### ERR-16 item 4 deep-check (new R_rad flag)

The errata's new Level B flag is **verified correct and can be upgraded to resolved**: for a short dipole the uniform-current value R_rad = 80π²(ℓ/λ)² ≈ 790(ℓ/λ)² Ω and the triangular-current value R_rad = 20π²(ℓ/λ)² ≈ 197(ℓ/λ)² Ω are the standard textbook pair (Balanis/Stutzman–Thiele convention; the factor-4 difference follows from the halved current moment, power ∝ |moment|², with R_rad defined against peak I₀). Inst-06 §7.2.1 prints the uniform-current 790 value against a triangular current distribution — the flag is legitimate; the errata's 790-vs-197 statement is numerically right. **Disposition: verified; both conventions documented, no silent choice needed.**

---

## B. Residual items (non-blocking)

- **R-1 [MINOR, cosmetic]** ERR-01's own unit-check line contains a bookkeeping slip: it writes `a²/c³ = (m²/s⁴)/(m³/s³) = s/m`, but the correct intermediate is `1/(m·s)`; the stated final result `J/s = W` is nonetheless correct (J·m × 1/(m·s) = J/s). Errata text only; physics unaffected.
- **R-2 [MINOR, deferred-by-errata]** `00_metadata.json` still carries two cosmetic drifts the errata explicitly deferred "to next revision": `sections_completed` claims "glossary ~65 terms" (actual ~54 rows) and the equations list says "cyclotron frequency ≈ 28 GHz per tesla" without noting ω_c is in rad/s. Both are index/metadata-level, not body-text errors.
- **R-3 [MINOR, optional]** ERR-14 resolved B55–B60 via the authoritative citation table rather than prose edits; if a corpus-level citation pass runs, the drop-in `[D12-B55]`–`[D12-B60]` insertions in the table can be applied verbatim.
- **R-4 [MINOR]** ERR-11 required the metadata `equations` entry be updated; **this re-audit has now applied that edit** (line ~187 now carries the corrected √3e²γ/(8π²ε₀ρ) prefactor). No other stale formula-level entries found in the metadata list.
- **R-5 [INFO]** Figures 14.1/14.2 remain unrendered (ERR-17) — deferred to corpus owner; textual content accurate.

---

## C. Final readiness assessment

**Verdict: READY — promote to `complete_audited`.**

All CRITICAL (ERR-01) and MAJOR (ERR-02–ERR-11) items are corrected in the errata and every corrected value was independently recomputed and confirmed. All MODERATE items are either corrected (ERR-12, ERR-13), authoritatively dispositioned (ERR-14 citation mapping, ERR-15 coverage note), or carry explicit justification (ERR-16 deferred metadata cosmetics). All MINOR items are dispositioned or explicitly deferred with recorded rationale. The audit's meta-conclusion stands: every original error was arithmetic/algebraic transcription of correct physics, and the errata's corrections are themselves verified — no new scientific errors introduced (one cosmetic bookkeeping slip, R-1).

**Metadata action taken in this pass:** `status` → `complete_audited`; `errata` array records this re-audit; `equations` entry for the synchrotron spectrum updated to the ERR-11 canonical form.
