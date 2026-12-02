---
title: "PHYS-D05 — ERRATA 02: Second-audit-pass corrections and dated supplements"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D05-foundations-philosophy/installments/PHYS-D05-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** `audit/PHYS-D05_AUDIT.md` second-pass errata items E-1, E-2, E-3, E-4 (duplication half), E-5, and the metadata half of E-6 · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4 these are dated correction notes and supplements, **not** silent edits to audited prose; they are authoritative for the passages they amend until a revision pass inserts them into the installments. This file deliberately covers only findings **new to the second audit pass**; the first-pass fi"
---
# PHYS-D05 — ERRATA 02: Second-audit-pass corrections and dated supplements

**Date:** 2026-11-24 · **Basis:** `audit/PHYS-D05_AUDIT.md` second-pass errata items E-1, E-2, E-3, E-4 (duplication half), E-5, and the metadata half of E-6 · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4 these are dated correction notes and supplements, **not** silent edits to audited prose; they are authoritative for the passages they amend until a revision pass inserts them into the installments. This file deliberately covers only findings **new to the second audit pass**; the first-pass findings F-1–F-10 and their dispositions live in `installments/PHYS-D05-ERRATA-01.md` (parallel agent) and are not duplicated here.

---

## E2-1 (MODERATE): Inst-07 §8.1.2 — displacement vs. strain units slip

**Location:** `installments/PHYS-D05-Inst-07.md` line 48, §8.1.2 (evidence pipeline / experiment–observation gradient).

**Error.** The text reads "ultra-stable interferometry to ~10⁻¹⁹ strain sensitivity." The figure ~10⁻¹⁹ is a *displacement* sensitivity in metres; LIGO's characteristic *strain* sensitivity is ~10⁻²³ Hz⁻¹/². In a treatise whose central discipline is dimensional discipline, conflating m with dimensionless strain is a units error.

**Correction (dated note, applies at line 48).** Replace "~10⁻¹⁹ strain sensitivity" with:

> "ultra-stable interferometry to ~10⁻¹⁹ m displacement sensitivity (~10⁻²³ strain·Hz⁻¹/²) [Level A for the engineering]"

Authoritative instrument values belong to D41 (experimental physics); this note supplies only the unit-corrected figures. Verification source: LIGO instrument papers (e.g., Aasi et al. 2015, *Class. Quantum Grav.* 32, 074001). **Disposition:** RESOLVED by this erratum pending revision-pass insertion.

---


![PHYS-D05 Foundations and Philosophy of Physics: Entropy of free expansion ΔS=k_B ln(V₂/V₁)](assets/plots/entropy_mixing.png) <!-- asset:PHYS-D05-entropy_mixing.png -->
## E2-2 (MODERATE): Missing canonical position — Inference to the Best Explanation (IBE) / abduction

**Finding.** IBE is never developed as a named position. It appears only parenthetically (Inst-07 §10.7.4, "inference to the best explanation literature"). IBE — Lipton's/Harman's lineage — is a canonical member of the explanations literature that sits between the DN model (§5.1) and the causal-mechanical and interventionist accounts (§6.9.3–6.9.4). It is a scope-appropriate addition for Part 5/6's "canonical positions" map, so it is supplemented here rather than deferred.

**Supplement (dated, to be inserted as a new subsection — suggested: §6.9.2a or §10.7.x — on the next revision pass):**

> **IBE / abduction.** *Inference to the best explanation* holds that when several hypotheses are compatible with the evidence, we should infer the one that would, if true, *best explain* the evidence — where "best" trades off **loveliness** (simplicity, coherence, unifying scope, conservative extension) against **independent evidential support** (how much the hypothesis predicts beyond the motivating observations) [Level C for the taxonomy; Lipton 2004; Harman 1965]. IBE is *abductive* in Peirce's sense: it infers an existence claim from an observed effect rather than deducing a prediction. Its relation to the machinery already here is precise: "loveliness" is a qualitative ancestor of the Bayesian model-comparison machinery of §4.2/§6.4 — the informal trade-off formalizes into marginal-likelihood ratios under the semantic view (§4.1); "independent support" is exactly the accommodation-vs-novelty distinction, since a hypothesis explaining only its motivating data earns no IBE credit beyond its prior. Classic objections: **van Fraassen's problem** (best explanation may still be false) and the **underlying-mechanism worry** (IBE can select for loveliness over truth — cf. pessimistic induction). Verdict per the §14.3 protocol: IBE is a legitimate *heuristic for hypothesis generation and ranking*, not an independent confirmation relation; its conclusions must still pass through Bayesian updating (§6.4) or the DN/causal-mechanical adequacy criteria (§5.1, §6.9). [Level C for the standard characterization; Level D on whether "best explanation" adds evidential force beyond its Bayesian formalization.]

**Bibliographic note:** Harman (1965, *Philosophical Review* 74, 88–95) and Lipton (2004, *Inference to the Best Explanation*, 2nd ed.) should be added to `plan/BIBLIOGRAPHY.md` on the next gap-fill pass; they are real, correctly attributed works. **Disposition:** RESOLVED as dated supplement; formal §-number insertion deferred to revision pass.

---

## E2-3 (MODERATE): Underdeveloped position — frequentist hypothesis testing / p-value / 5σ culture

**Finding.** §8.2.3 treats uncertainty idioms and Inst-07 §8.4.3 mentions look-elsewhere effects, but the treatise never addresses p-value philosophy, Neyman–Pearson error-rate logic, type-I/II trade-offs, or why physics adopted the 5σ convention — material to Part 8's "epistemology of evidence" and to the 1919-eclipse/OPERA case analyses.

**Supplement (dated, suggested insertion: §8.2.4a or §8.4.x on next revision pass):**

> **Frequentist testing vs. Bayesian updating.** Physics' dominant evidential idiom is *frequentist hypothesis testing*: a null H₀ is rejected when the statistic falls in a rejection region chosen to control the **type-I error rate** α (α = 0.05, or 5.7×10⁻⁷ one-sided for 5σ). Neyman–Pearson makes the trade-off explicit: for fixed n, shrinking α inflates the **type-II rate** β; power 1−β is what design actually optimizes [Level A for definitions; Level C for the philosophical reading]. The **p-value** is P(data at least this extreme | H₀ true) — *not* P(H₀ true) — and the 2016 ASA statement exists because this conditional-vs-posterior conflation is endemic. Physics' **5σ convention** (p ≈ 3×10⁻⁷ one-sided, Gaussian) is historically contingent — adopted amid particle-physics look-elsewhere problems — and functions as a *social* evidential standard pricing in unknown systematics and multiplicity that the formal calculus does not capture [Level C]. The rivalry with Bayesian updating (§6.4, §8.2) is genuine but asymmetric: frequentism answers "how surprising is this data if H₀?"; Bayesianism answers "how much should I believe H₁?" Reporting *both* σ and posterior odds is the field's pragmatic synthesis [Level C; philosophical position]. The 1919 eclipse (§7.4.1) and OPERA (§8.4.3) cases show both strengths (pre-registered thresholds resist post-hoc rationalization) and weaknesses (σ-counts are silent on whether the systematic-error model is right — where both cases turned). [Level C throughout; Level D on whether any single framework should be mandated.]

**Bibliographic note:** Neyman & Pearson (1933), Fisher (1925/1935), ASA p-value statement (Wasserstein & Lazar 2016, *Am. Stat.* 70, 129–133) are real works; add to `plan/BIBLIOGRAPHY.md` on next gap-fill pass. **Disposition:** RESOLVED as dated supplement; formal §-number insertion deferred to revision pass.

---

## E2-4 (MINOR): Worked-example duplication — dispositions

Three worked examples are near-verbatim repeated across installments, labeled "cross-checks" but costing ~600–800 redundant words against S-directive economy. **Dispositions (revision pass; do not rewrite audited prose):**

| Example | Locations | Disposition |
|---|---|---|
| Kepler III → T = 2π√(a³/GM) | Inst-01 §2.4.3 WE1; Inst-05 §5.1.1 | Keep Inst-01 (historical context); compress Inst-05 to a 2–3 sentence cross-reference with the result only. |
| Stokes/quadratic drag on 1 mm sphere | Inst-03 §3.4.2 WE2; Inst-04 §4.7.3 WE4 | Keep both — Inst-04 adds the dimensionless-group derivation F = ρv²d²Φ(Re), which is *not* redundant; compress only the shared kinematics (~150 words) in Inst-04. |
| Poisson n=9, λ₀=4 vs λ₁=9 → BF≈10 | Inst-04 §4.2.3 WE3; Inst-05 §6.4.3 | Keep Inst-04 (likelihood derivation); Inst-05 keeps only the posterior-odds restatement (~80 words) — its point is the Bayesian interpretation, not the arithmetic. |

All three repetitions are arithmetically correct (audit §A.1); the issue is economy only.

---

## E2-5 (MINOR): Exact corrections register

1. **Stray `{` in Inst-05 §5.1.3** — line ~60: a lone `{` between the "### 5.1.3 Objections" heading and the objections list. Correction: delete the line. Harmless markdown artifact.
2. **Poincaré date inconsistency** — Inst-02 §2.6.9 dates *Science and Hypothesis* **1902** (French original — correct); Inst-05 §5.2 (line ~253) dates it **1905** (English translation year). Correction on revision pass: harmonize to "1902 (French; English tr. 1905)" in Inst-05. Both dates are real; the fix is annotation.
3. **g−2 "12 significant figures"** — Inst-05 §5.2 (line ~183): "the anomalous magnetic moment of the electron to 12 significant figures." Audit A-2: theory–experiment agreement is ~10–11 significant figures / ~0.2 ppb. Correction: "~10 significant figures" or "parts-per-billion." Inst-06 §6.7 (line ~67) already uses the hedged "~10 significant figures" — only the Inst-05 instance needs fixing.
4. **Inst-06 header word count** — header states 12,695; `wc -w` gives 12,815; `00_metadata.json` correctly uses 12,815. Hygiene only: update header on revision pass.
5. **`00_metadata.json` `equations: []`** — empty despite ~13 worked-example equation sets. **Applied this pass:** populated with the worked-example inventory (13 entries).
6. **`00_metadata.json` `concepts` duplicates** — 26 duplicate strings (deflationary/selective realism, Newman objection, multiple realizability, supervenience, downward causation, unificationist explanation, best-system account, theory-ladenness, emergence family, ceteris paribus, arrow of time, causation variants, structural-realism variants). **Applied this pass:** deduplicated preserving first-occurrence order (148 → 122 strings).
7. **Audit E-6 emergence-table Level tag** — Inst-08 §13.2.2 table (lines ~476–480) gives "Epistemic emergence … Level B" while §12.3.1 and the §14.3 ledger use Level C for weak/epistemic and Level D for strong. Correction on revision pass: epistemic-emergence row → Level C. Recorded for a complete errata trail.

---

## Disposition summary

| Item | Severity | Disposition |
|---|---|---|
| E2-1 strain/displacement units | MODERATE | Corrected by dated note above; insert on revision pass |
| E2-2 IBE/abduction missing | MODERATE | Supplement text supplied; insert as new § on revision pass |
| E2-3 frequentist/5σ underdeveloped | MODERATE | Supplement text supplied; insert as new § on revision pass |
| E2-4 worked-example duplication | MINOR | Dispositions tabled; compress on revision pass |
| E2-5 minor corrections (brace, Poincaré, g−2, header, metadata, emergence Level) | MINOR | Exact corrections registered; metadata fixes applied programmatically this pass |

**Status:** ERRATA-02 applied to metadata and registered as authoritative dated corrections; installment prose unchanged per §S4. **Ready for re-audit** of `audit/PHYS-D05_AUDIT.md` items E-1, E-2, E-5, and the metadata portion of E-6.
