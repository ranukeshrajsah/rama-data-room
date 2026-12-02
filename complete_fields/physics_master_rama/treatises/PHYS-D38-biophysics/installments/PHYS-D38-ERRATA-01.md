---
title: "PHYS-D38 ERRATA-01 — corrections to audit findings ERR-1–ERR-8"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-25
date: "2026-11-25 · **Source:** `audit/PHYS-D38_AUDIT.md` §F (ERRATA table)"
standard_applied: "`standards/STANDARDS_ADDENDUM.md` S4 — corrections are recorded here as dated errata; no installment prose has been silently rewritten. Where a correction is a pure bibliographic/formatting repair (not prose), the original file is edited with a note in this document."
status_effect: "with ERR-1–ERR-8 resolved or formally waived below, the treatise is ready for a **re-audit**; metadata status remains `audited_with_flags` pending that re-audit."
---
# PHYS-D38 ERRATA-01 — corrections to audit findings ERR-1–ERR-8

**Date:** 2026-11-25 · **Source:** `audit/PHYS-D38_AUDIT.md` §F (ERRATA table)
**Standard applied:** `standards/STANDARDS_ADDENDUM.md` S4 — corrections are recorded here as dated errata; no installment prose has been silently rewritten. Where a correction is a pure bibliographic/formatting repair (not prose), the original file is edited with a note in this document.
**Status effect:** with ERR-1–ERR-8 resolved or formally waived below, the treatise is ready for a **re-audit**; metadata status remains `audited_with_flags` pending that re-audit.

---

## ERR-1 (MAJOR) — Inst-09 §7.3.9, Worked Example D38-WE-15: Hill muscle force–velocity power maximum is wrong

- **Original claim (location):** `installments/PHYS-D38-Inst-09.md`, §7.3.9, WE-15 Steps 3–4, plus the §7.3.9 bullet/continuity note at lines ~180–181. Claims: "solving d(Fv)/dv = 0 gives v_max = b = 0.125 m/s, where F = F₀/2 = 100 N and P_max = 12.5 W"; "specific power = 25 W/kg"; "metabolic power ~50–60 W, η ≈ 0.2"; interpretation "maximum power at ~25% of maximum velocity."
- **Why it is wrong:** substituting v = b into Hill's equation does not yield F = F₀/2 (that would require (F₀+a)(2b) = (F₀+a)b, i.e., a factor of two error), and v = b does not satisfy d(Fv)/dv = 0.
- **Correct re-derivation (verified 2026-11-25):**

  Hill's equation: (F + a)(v + b) = (F₀ + a)b, with a = 50 N, b = 0.125 m/s, F₀ = 200 N.

  1. Constant: (F₀ + a)b = 250 × 0.125 = 31.25 N·m/s.
  2. Force–velocity relation: F(v) = 31.25/(v + 0.125) − 50 (N), for 0 ≤ v ≤ v₀ = 0.5 m/s. Check limits: v=0 → F=200 N = F₀ ✓; v=0.5 → F = 31.25/0.625 − 50 = 0 N = 0 ✓ (F=0 at v₀ by Hill construction).
  3. At the claimed point v = b = 0.125 m/s: F = 31.25/0.25 − 50 = 75 N (not 100 N); P = Fv = 75 × 0.125 = **9.375 W** (not 12.5 W).
  4. Power P(v) = v·F(v) = 31.25v/(v+0.125) − 50v. Maximize: dP/dv = 31.25·[(v+0.125) − v]/(v+0.125)² − 50 = 31.25·0.125/(v+0.125)² − 50 = 0 → (v + b)² = (F₀+a)b²/(50·(F₀+a))·... precisely (v+b)² = 31.25·0.125/50 = 0.078125 (m/s)² → v* + b = 0.27951 m/s → **v* ≈ 0.1545 m/s ≈ 0.155 m/s**.
  5. F* = 31.25/0.27951 − 50 ≈ **61.9 N**; P_max = F*·v* ≈ 61.9 × 0.1545 ≈ **9.56 W** (≈9.5 W).
  6. General closed form (for Hill parameters a, b, F₀): the optimum satisfies (v*+b)² = (F₀+a)b²/a, i.e., v* = b(√((F₀+a)/a) − 1); at optimum F* = (√(F₀+a) − √a)²·(b/b)... equivalently F*/F₀ ≈ 0.31 for a/F₀ = 0.25 — **not** F₀/2, and the optimum occurs at v*/v₀ ≈ 0.31 (not b/v₀ = 0.25 as a rule).
- **Corrected downstream values:** specific power = 9.56/0.5 ≈ 19 W/kg (moderate, still physiological); metabolic comparison at ~40–48 W gives η ≈ 0.2–0.24 — the qualitative efficiency commentary survives but should be re-anchored to P_max ≈ 9.5 W.
- **Evidence level:** Level A derivation (pure algebra from Hill's law; Hill 1910, D38-B79-tier). Audit re-derivation agrees (audit §B).
- **Affected file:** `installments/PHYS-D38-Inst-09.md` §7.3.9 WE-15 (lines ~146, ~180–181). Prose not edited; readers must apply this erratum. Re-audit should verify the corrected numbers.


![PHYS-D38 Biophysics: Rugged folding landscape V(x) (Boltzmann-weighted)](assets/plots/folding.png) <!-- asset:PHYS-D38-folding.png -->
## ERR-2 (MINOR) — Inst-04 §5.1.1: k_BT = 2.66 kJ/mol should be 2.58 kJ/mol

- **Original claim (location):** `installments/PHYS-D38-Inst-04.md` §5.1.1, line ~245: "At T = 310 K (physiological), k_BT = 4.28 pN·nm = **2.66 kJ/mol**."
- **Correct value:** N_A·k_B·T at T = 310 K = (6.02214076×10²³)(1.380649×10⁻²³)(310) J/mol = **2.576 ≈ 2.58 kJ/mol**, consistent with Inst-01 (WE-1), Inst-03, and Inst-13. The 4.28 pN·nm figure is correct (k_BT = 4.28×10⁻²¹ J at 310 K); only the molar conversion was wrong (2.66 would correspond to ~T = 320 K).
- **Evidence level:** Level A (CODATA-exact constants).
- **Affected file:** `installments/PHYS-D38-Inst-04.md` §5.1.1.

## ERR-3 (MINOR) — Inst-04 WE-6 closing remark: weaker-bond rupture force does not follow from stated loading rate

- **Original claim (location):** `installments/PHYS-D38-Inst-04.md` WE-6 (Bell–Evans rupture, line ~283): "weaker bonds (x_b = 0.1 nm, k₀ = 1 s⁻¹) rupture at ~10–30 pN, consistent with single-molecule force spectroscopy measurements."
- **Problem:** at the stated loading rate r = 1000 pN/s, the Bell–Evans–Ritchie formula gives, with k_BT/x_b = 4.11/0.1 = 41.1 pN and argument r·x_b/(k₀·k_BT) = (1000×0.1)/(1×4.11) ≈ 24.3, F* ≈ 41.1 × ln(24.3) ≈ 41.1 × 3.19 ≈ **131 pN** — not 10–30 pN. The 10–30 pN figure corresponds to much lower loading rates (r ~ 1–10 pN/s, e.g., optical-tweezer or cell-pulling regimes) or smaller k_BT/x_b; it was stated without its own parameters.
- **Correction:** read the remark as typical of low-loading-rate experiments; at AFM rates (r = 1000 pN/s) the same parameters predict ~130 pN. Any future revision should either state the loading rate for the 10–30 pN range or restate it as ~130 pN under the example's parameters.
- **Evidence level:** Level B (Bell model phenomenology).
- **Affected file:** `installments/PHYS-D38-Inst-04.md` WE-6.

## ERR-4 (MINOR) — Inst-06 §6.1.1: broken LaTeX

- **Original defect (location):** `installments/PHYS-D38-Inst-06.md` §6.1.1 (lines ~80–82, ~89): literal `G($\boldsymbol{x}$)` renders as `G($boldsymbol{x}$)` because the backslash was lost; `k_{\nm B}T` appears twice as `k_{\nm B}T` split across a line break producing `k_{

m B}T` fragments.
- **Intended rendering:** $G(\boldsymbol{x})$ for the free-energy surface over conformational coordinates; $k_{\rm B}T$ for thermal energy in both instances.
- **Status:** formatting repair. Because these are unambiguous typographical losses (not prose), the original file **has been edited in place** on 2026-11-25 to restore `\boldsymbol` and `\rm`; this errata entry is the dated correction note required by S4. Readers of the pre-edit version should treat `boldsymbol{x}` as `\boldsymbol{x}` and `k_{\nm B}T` as `k_{\rm B}T`.
- **Affected file:** `installments/PHYS-D38-Inst-06.md` §6.1.1.

## ERR-5 (MINOR) — Inst-10 §7.5.1: photon-count wording conflates absorbed vs incident photons

- **Original claim (location):** `installments/PHYS-D38-Inst-10.md` §7.5.1 (line ~134): "~5–14 photons **at the cornea** trigger behavioral responses in dark-adapted humans (Hecht, Shlaer & Pirenne 1942)."
- **Correct statement:** Hecht–Shlaer–Pirenne (1942) measured a quantum efficiency of ~5–14% — i.e., **~5–14 photons absorbed by the rods** (roughly ~50–150 photons incident at the cornea after ocular transmission losses) suffice for a behavioral response at the absolute visual threshold. The treatise's own cascade description (single photon → ~1–3% dark-current suppression per rod, ~100–1000 rods pooled) is consistent with the absorbed-photon figure.
- **Evidence level:** Level A/B (classic psychophysical + single-rod electrophysiology measurements).
- **Affected file:** `installments/PHYS-D38-Inst-10.md` §7.5.1.

## ERR-6 (MINOR, optional) — convention notes for WE-7 and WE-11

- **WE-7 (Inst-04 §5.1.5, line ~293):** the iterative/bracketing inversion of the Marko–Siggia formula is clunky but numerically correct (z ≈ 0.93L ≈ 15.3 µm at F = 5 pN). Recommended future improvement only: a one-line note that the solution was obtained by bisection on u ∈ (0,1); no correction required.
- **WE-11 (Inst-06 §6.1.1, line ~84):** the Rouse time quoted, τ_R = ζN²b²/(3π²k_BT), is the **longest Rouse mode** relaxation time; the first-mode time τ₁ differs by an O(1) convention factor depending on whether one uses p = 1 vs the full mode sum. Recommended future improvement only: state "longest relaxation time (p = 1 Rouse mode)"; the ~2.7 µs value and Level-C caveat are otherwise correct.
- **Evidence level:** Level B/C respectively. No file edits required; recorded for completeness.

## ERR-7 (MODERATE) — plant biophysics coverage gap: formal waiver

- **Gap:** no treatment of plant biophysics — stomatal mechanics/aperture physics, cell-wall (cellulose–microfibril) biomechanics, photosynthetic light-harvesting antenna physics as a physical system, phototropism/gravitropism signal transduction.
- **Disposition:** **WAIVED** for this edition, per audit §G recommendation ("does not block COMPLETE status if explicitly waived with justification"). Justification: (i) the domain's core mandate — physical mechanisms of life across molecules, cells, tissues, organisms — is fully covered across all 15 parts; (ii) plant-specific phenomena are instances of already-covered mechanisms (osmotic/pressure mechanics §5.2.x, light–matter interaction and photochemistry §4.x/§7.5, biomechanics §7.3, signal transduction §7.4); (iii) cross-domain homes exist in D09 (continuum) and D19/D20 for plant physiology-adjacent material. **Recorded as a known limitation** for a future expanded edition; recommend a §7.x or Part-6 addendum "Plant biophysics" (stomata, cell wall, light harvesting, tropisms) when the treatise is next revised.
- **Evidence level:** editorial/coverage decision, not a scientific claim.

## ERR-8 (MINOR) — B123 Williams 1957 DOI: verified and corrected

- **Original entry:** `plan/BIBLIOGRAPHY.md` B123 recorded doi:10.1111/j.1558-5646.1957.**tb02862**.x, flagged in Inst-14 §15.3 as "not independently re-verified against the publisher."
- **Verification attempt (2026-11-25):** web search resolved the article via the Oxford Academic publisher record (academic.oup.com/evolut/article-abstract/11/4/398/6868137), which gives the canonical DOI as **10.1111/j.1558-5646.1957.tb02911.x** — the DOI in B123 was not merely unverified but **incorrect** (tb02862.x does not resolve to this article).
- **Action taken:** `plan/BIBLIOGRAPHY.md` B123 has been **corrected in place** (bibliographic metadata repair, not prose) to doi:10.1111/j.1558-5646.1957.tb02911.x with a verification note appended. No do-not-cite marking is required; the entry is verified citable. The flag in Inst-14 §15.3 line ~130 remains as historical record and is superseded by this erratum.
- **Residual:** quantum-biology topic-specific reviews (Ritz 2000 radical-pair magnetoreception; Engel 2007 photosynthetic coherence) remain unkeyed — still acceptable as documented gaps; add keys if the bibliography is expanded.
- **Evidence level:** bibliographic verification (publisher record).
- **Affected files:** `plan/BIBLIOGRAPHY.md` B123 (edited); `installments/PHYS-D38-Inst-14.md` §15.3 (flag superseded, not edited).

---

## Summary of errata dispositions

| ID | Severity | Disposition |
|---|---|---|
| ERR-1 | MAJOR | Corrected values documented above (v*≈0.155 m/s, F*≈62 N, P_max≈9.5 W); Inst-09 prose unchanged pending re-audit |
| ERR-2 | MINOR | Correct value 2.58 kJ/mol documented; Inst-04 prose unchanged |
| ERR-3 | MINOR | Remark reinterpreted with correct parameters (~131 pN at r=1000 pN/s); Inst-04 prose unchanged |
| ERR-4 | MINOR | LaTeX restored in place in Inst-06 §6.1.1 (dated note here per S4) |
| ERR-5 | MINOR | Absorbed-vs-incident photon wording corrected above; Inst-10 prose unchanged |
| ERR-6 | MINOR | Optional convention notes recorded; no edits |
| ERR-7 | MODERATE | Plant-biophysics gap formally waived for this edition |
| ERR-8 | MINOR | B123 DOI verified against OUP record and corrected in BIBLIOGRAPHY.md; citable |

**Next step:** independent re-audit (`standards/AUDIT_PROMPT.md`) to confirm ERR-1–ERR-5 corrections and clear `audited_with_flags` → `complete_audited`.
