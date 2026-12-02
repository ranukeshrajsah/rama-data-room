---
title: "PHYS-D25 — RE-AUDIT (post-errata verification)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/audit/PHYS-D25_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Auditor:** independent re-audit pass per `standards/AUDIT_PROMPT.md` (auditor did not write installments, errata, or the expansion installment)"
scope: "disposition of `installments/PHYS-D25-ERRATA-01.md` (E1–E12) and `installments/PHYS-D25-Inst-12-PART13-EXPANSION.md` (E9); re-verification of all 5 MAJOR items; spot-check of moderates and Tier-6 bibliography additions."
method: "independent recomputation (Python float64) of every corrected worked example; section-level read of all affected passages; key-census of Part-13 expansion against `plan/BIBLIOGRAPHY.md`; external spot-check of B112–B146 entries against journal records."
---
# PHYS-D25 — RE-AUDIT (post-errata verification)

**Date:** 2026-11-24 · **Auditor:** independent re-audit pass per `standards/AUDIT_PROMPT.md` (auditor did not write installments, errata, or the expansion installment)
**Scope:** disposition of `installments/PHYS-D25-ERRATA-01.md` (E1–E12) and `installments/PHYS-D25-Inst-12-PART13-EXPANSION.md` (E9); re-verification of all 5 MAJOR items; spot-check of moderates and Tier-6 bibliography additions.
**Method:** independent recomputation (Python float64) of every corrected worked example; section-level read of all affected passages; key-census of Part-13 expansion against `plan/BIBLIOGRAPHY.md`; external spot-check of B112–B146 entries against journal records.

---

## 1. Errata-disposition verdict

| Erratum | Severity | Disposition | Re-audit result |
|---|---|---|---|
| E1 | MAJOR | corrected in ERRATA-01 | **VERIFIED** — recomputation confirms fix (i): b′ = (x̂−ẑ)/√2 gives E(a,b)=E(a′,b)=E(a′,b′)=−1/√2, E(a,b′)=+1/√2, S = −2√2 = −2.82843. Original prose retained per STANDARDS_ADDENDUM S4; errata is authoritative. |
| E2 | MAJOR | corrected in ERRATA-01 | **VERIFIED** — b′ = (ŷ−x̂)/√2 gives E-values (−c, +c, −c, −c) and S = −2√2. Correct. |
| E3 | MAJOR | corrected in ERRATA-01 + metadata | **VERIFIED** — overlap ⟨ψ̃_f|ψ_i⟩ = δ/√2 (unnormalized); A_w = 1/δ = 100.0 at δ=0.01; P_post = (δ²/2)/(1+(1−δ)²) = 2.525×10⁻⁵ ≈ 2.53×10⁻⁵ ≈ 1 in 39,600. `00_metadata.json` experiments entry (line ~521) already corrected with explicit note. Inst-09 prose retains original numbers — acceptable under S4. |
| E4 | MAJOR | corrected in ERRATA-01 | **VERIFIED** — nucleon dE/dt = λ₀ℏ²/(4r_C²m₀) = 1.67×10⁻⁴⁴ J/s ≈ 1.7×10⁻⁴⁴ J/s ≈ 1.0×10⁻²⁵ eV/s; gram-scale 2.0×10⁻²⁰ J/s = 2.0×10⁻²⁰ W; pW aside ≈ 2×10⁻⁵ pW/kg. All match errata. |
| E5 | MAJOR | corrected in ERRATA-01 | **VERIFIED** — ρ_F and ρ_SF each have two orthogonal branches ⇒ S = 1 bit each (not m); I(S:F) = 1+1−1 = 1 bit. Conclusion preserved; intermediate steps fixed. |
| E6 | MODERATE | corrected in ERRATA-01 | **VERIFIED** — quantum min 5−4√5 = −3.9443; −√5 ≈ −2.236 is ϑ(G). Inst-02 §2.9.3 prose retains "(= −√5)" gloss — authoritative errata covers it. |
| E7 | MODERATE | corrected in ERRATA-01 | **VERIFIED** — λ_N₂ = h/√(2πm_N₂k_BT) = 1.905×10⁻¹¹ m ✓; cross-section π(10⁻⁶)² is 1-μm-radius; τ_dec ≈ 4×10⁻²⁶ s within declared Level-C. |
| E8 | MODERATE | corrected in ERRATA-01 | **VERIFIED** — S = 2.697±0.015 is B47 (Aspect–Dalibard–Roger, PRL 49, 1804, Dec 1982); naive σ = 46.5, systematics-aware ≈13σ. Inst-08 §8.1 prose retains the conflation — authoritative errata covers it. |
| E9 | MODERATE | expansion installment | **VERIFIED** — see §2. |
| E10 | MINOR | corrected in ERRATA-01 | **VERIFIED** — Gleason venue Indiana Univ. Math. J. 6, 885–893 (1957) is correct; matches B76. |
| E11 | MINOR | harmonization noted | **VERIFIED** — Inst-02 "800 m fiber" vs Inst-08 "~400 m"; literature ~400 m station separation. FC significance harmonized to ~5–6σ in errata. Prose untouched per S4. |
| E12 | MINOR | resolved | **VERIFIED** — B112–B146 (35 entries) added; pending list superseded; bibliography at 146 entries. |

## 2. E9 — Part-13 expansion (`PHYS-D25-Inst-12-PART13-EXPANSION.md`, 5,039 w)

- **Glossary:** three defined-term tables totaling ~155 rows across states/formalism, interpretations, and no-go/experiments/resources — meets the ~150-term target; every row has a definition and Level/src tag.
- **Scientist table:** ~55 rows, canonical names consolidated from metadata role-variants (Tsirelson×2, Leggett×2, Bohr×2 merged); undated entries marked "—" rather than fabricated.
- **Landmark-experiment table:** ~28 rows covering Bell tests, loophole-free trio, cosmic tests, LG/KS/KCBS, weak-measurement/eraser/Cheshire-cat, Wigner's-friend, network nonlocality, collapse bounds — matches audit requirement.
- **Interpretation matrix:** 13 families (Copenhagen, many-worlds, Bohmian, QBism, GRW/CSL, relational, modal, consistent histories, TSVF, transactional, superdeterminism, statistical/ensemble, PBR meta) with ontology/collapse/determinism/nonlocality/status/relativistic-extension columns.
- **Key resolution:** every `[D25-Bnn]` citation in the file resolves to `plan/BIBLIOGRAPHY.md` (B01–B146 all exist; no fabricated keys).
- **Audit-corrected values used:** A_w = 1/δ = 100 ("Anomalous weak value" row), Aspect S = 2.697±0.015 → B47 with ~46σ-naive/~13σ-systematics annotation, Weihs ~400 m — all consistent with errata.
- **Waived items** (Haroche/Wineland, photonic Darwinism, levitated optomechanics) carry no keys, matching the audit waiver list.

## 3. Moderates and bibliography additions

- KCBS 5−4√5 ≈ −3.944 (E6), λ_N₂ ≈ 1.9×10⁻¹¹ m (E7), Aspect→B47/1982 (E8) — all recomputed/confirmed.
- **B112–B146 spot-check (all verified real against journal records):** Howard et al. *Nature* 510, 351 (2014); Veitch et al. *PRL* 108, 220403 (2012); Dixon et al. *PRL* 102, 173601 (2009); Bose et al. *PRL* 119, 240401 (2017); Marletto–Vedral *PRL* 119, 240402 (2017); Popescu–Rohrlich *Phys. Lett. A* 169, 411 (1991); Shin et al. *Nat. Commun.* 10, 4447 (2019); Sun et al. *Nat. Photonics* 13, 687 (2019); Conway–Kochen *Found. Phys.* 36, 1441 (2006); Cramer *RMP* 58, 647 (1986); Omnès *RMP* 64, 339 (1992); Gell-Mann–Hartle *PRD* 47, 3345 (1993); Wootters *PRL* 80, 2245 (1998); Peres–Horodecki *PLA* 223, 1 (1996); plus AAV 1988, Hosten–Kwiat 2005, Resch/Denkmark/Palacios-Laloy/Kirchmair/Borges, Kim/Ma eraser chain, DeWitt, Eberhard, Bacciagaluppi–Crull, Penrose/Diósi, Kolmogorov, Wheeler. No fabricated entries.

## 4. Residual observations (non-blocking)

1. **Cosmetic:** `plan/BIBLIOGRAPHY.md` Tier-6 header reads "B112–B141" but entries run through B146 — header range should read B112–B146.
2. **Cosmetic:** `00_metadata.json` `sections_completed` Part-7b narrative still quotes the pre-correction weak-value numbers (A_w = √2/δ ≈ 141.42, P ≈ 1.26×10⁻⁵) — it accurately describes what Inst-09's prose literally contains; the authoritative corrected values live in the experiments array (already fixed) and ERRATA-01.
3. **Standing flags:** 't Hooft venue in B140 flagged for confirmation before formal citation (documented in entry); installment prose retaining pre-errata numbers is intentional per S4 — ERRATA-01 + Inst-12 expansion are authoritative.
4. Original-audit verdict items all resolved: 5 MAJOR corrected (recomputed), moderates E6–E9 corrected/waived-resolved, minors E10–E12 recorded. No CRITICAL issues exist. No interpretive prose was altered.

## 5. Final verdict

**PASS — promote `00_metadata.json` status to `complete_audited`.**

All MAJOR errata verified by independent recomputation; all moderates verified; E9 resolved by the Part-13 expansion installment; bibliography integrity confirmed. Residual items are cosmetic and documented above.
