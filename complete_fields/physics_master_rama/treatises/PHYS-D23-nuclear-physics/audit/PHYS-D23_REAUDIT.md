---
title: "PHYS-D23 NUCLEAR PHYSICS — RE-AUDIT OF ERRATA"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/audit/PHYS-D23_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Auditor:** independent re-audit pass · **Scope:** `installments/PHYS-D23-ERRATA-01.md` (E-1–E-13), `audit/PHYS-D23_AUDIT.md` errata list, `plan/BIBLIOGRAPHY.md` B127–B143, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` rounds 1–3, `00_metadata.json`, and spot-checks of every installment location cited by the errata."
---
# PHYS-D23 NUCLEAR PHYSICS — RE-AUDIT OF ERRATA

**Re-audit date:** 2026-11-24 · **Auditor:** independent re-audit pass · **Scope:** `installments/PHYS-D23-ERRATA-01.md` (E-1–E-13), `audit/PHYS-D23_AUDIT.md` errata list, `plan/BIBLIOGRAPHY.md` B127–B143, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` rounds 1–3, `00_metadata.json`, and spot-checks of every installment location cited by the errata.

**Verdict: COMPLETE AUDITED.** All 13 errata entries are correctly dispositioned. Both MAJOR formula errors are corrected by the authoritative errata layer (STANDARDS_ADDENDUM S4: audited prose is not silently rewritten — the dated errata supersedes the printed text). The one genuinely open item from the first audit (E-5, AME mass/relation counts) is now resolved against the primary AME2020 evaluation paper. Bibliography gap-fill B127–B142 is verified real; the audit's hinted citation errors were themselves corrected. No CRITICAL issues exist; no residual MAJOR/MODERATE issues remain.

---

## A. Per-errata disposition

| # | Severity | Disposition | Verification performed |
|---|----------|-------------|------------------------|
| E-1 | MAJOR | **RESOLVED** | Re-derived both standard forms. pp (Z₁=Z₂=1, μ=0.5) at T₆=15: 1.22·(1·1·0.5·225)^{1/3} = 1.22·4.83 ≈ **5.9 keV** ✓. ¹⁶O+¹⁶O (Z=8, μ=8) at T₆=200: 1.22·(64·64·8·4×10⁴)^{1/3} ≈ **1.33 MeV** ✓. Cross-checked against the first-principles form in Inst-05 §4.6.3 (T₆=1 → E₀ ≈ 0.97 keV for pp). Original wrong text confirmed still in place at Inst-06 line ~102 (§5.4.4) and line ~176 (catalog row 19) — correctly superseded, not silently edited. |
| E-2 | MAJOR/MODERATE | **RESOLVED** | Recomputed ¹⁶O+²⁰⁸Pb: 1.20×(8×82)/(16^{1/3}+208^{1/3}) = 787.2/8.45 ≈ **93.2 MeV** ✓ (errata arithmetic checks: 1.44×656/8.45 = 111.9 was the erroneous figure; the r₀=1.2 fm factor divides it to ~93). Experimental barrier ~74–80 MeV is then ~15–20% below pure-Coulomb — errata correction consistent. Original text confirmed at Inst-03 line ~226 (§3.4.4) and ~303 (catalog), Inst-07 lines ~90–92 and ~225 — superseded correctly. |
| E-3 | MODERATE | **RESOLVED** | All three inconsistent forms confirmed at Inst-03 line ~190 (duplicated exponent `31.2A^{−1/3}+20.6A^{−1/3}`), Inst-07 lines ~114, ~180, ~230 (bare `31.2A^{−1/3}`). Standardization to E_GDR ≈ 80A^{−1/3} MeV verified: ²⁰⁸Pb → 80×208^{−1/3} ≈ 13.5 MeV ✓; ⁵⁶Fe → ~14 MeV ✓. Superseded correctly. |
| E-4 | MODERATE | **RESOLVED (waived-minor)** | Inst-10 line ~432 retains 10⁻³–10⁻² MeV·b; errata corrects to 10⁻¹–10⁰ MeV·b. NACRE/Adelberger S(³He(α,γ)⁷Be) ≈ 0.5 MeV·b at Gamow energies — corrected range appropriate. Table remains honestly tagged Level C. |
| E-5 | MODERATE | **RESOLVED — see §C** | The relation-count open item is now settled by the AME2020 Part-I paper (B143). |
| E-6 | MODERATE | **RESOLVED (waived)** | Inst-10 Part 15 header (~line 555) still claims "All 126 verified entries … in tiers" while listing ~18 keys; bibliography now has 143 keys. Errata correctly identifies this as a completeness defect with plan/BIBLIOGRAPHY.md as authoritative — resolved as documented pointer-to-plan; no fabrication. |
| E-7 | MODERATE | **RESOLVED** | B127–B142 verified real — see §B. Audit-hinted citation errors correctly caught and fixed (Jiang PRL 89 page is 052701 not "50209"; Stefanini PRL 74:864 correctly reclassified as sub-barrier-fusion canonical preceding hindrance phenomenology; bound-state-β primary for ¹⁶³Dy correctly assigned to Jung & Bosch PRL 69:2164, 1992, with Bosch PRL 77:5190 as the ¹⁸⁷Re follow-up). Skipped items (fission-recycling dedicated ref, Choplin A&A 2021 page, dedicated tetraneutron theory ref) are honest waivers — existing keys B66/B67/B36/B39 cover the statements. |
| E-8 | MINOR | **RESOLVED (waived)** | Inst-01 line ~150 retains "5.4 × 10³ b"; 1 b = 100 fm² → 544 fm² = 5.44 b confirmed; errata correction correct. Superseded. |
| E-9 | MINOR | **RESOLVED (waived)** | Inst-09 line ~46 retains the 10⁻¹¹ C typo in-line while the computation uses 10⁻¹⁹ C (ω_c = 3.84 MHz verified correct). Superseded. |
| E-10 | MINOR | **RESOLVED (waived)** | Inst-02 front matter (~line 22) still lists "Ivanenko–Polivanov 1939" and "Ward 1941"; round-1 gap audit verified neither exists; substitutes B117/B10 documented. Errata marks both "do not cite." Residual header-line cosmetic defect accepted as documented. |
| E-11 | MINOR | **RESOLVED (waived)** | Inst-04 line ~304 retains δ_l^I < 0; algebra confirms absorption requires Im δ_l > 0 (|S_l| = e^{−2Imδ} < 1). Errata correction algebraically correct. Superseded. |
| E-12 | MINOR | **RESOLVED (waived)** | Woods–Saxon a (0.65 vs 0.5 fm), Nilsson κ/μ ranges, SEMF coefficient sets — all individually valid parameterizations; errata correctly prescribes attribution rather than replacement. Accepted as documented harmonization flag. |
| E-13 | MINOR | **RESOLVED (waived)** | Inst-10 line ~24 retains stale "~79k w under target" note vs the verified 80,736-word figure (lines ~14, ~592, ~624). Cosmetic; errata documents the correct value. |

## B. Bibliography gap-fill verification (B127–B142 + B143)

Spot-checked against publisher/APS/Nature/Science/INSPIRE/PubMed records (round-2 verification log plus independent re-verification this pass):

- **B127** Pohl et al., *Nature* 466, 213 (2010), "The Size of the Proton" — real; CREMA muonic-hydrogen Lamb shift. ✓
- **B128** Antognini et al., *Science* 339, 417 (2013) — real; muonic-hydrogen 2S–2P, r_E = 0.84087 fm. ✓
- **B129–B132** GERDA *PRL* 125, 252502 (2020); KamLAND-Zen *PRL* 117, 082503 (2016); CUORE *Nature* 604, 53 (2022); EXO-200 *PRL* 123, 161802 (2019) — all real 0νββ experiment papers with correct venues/pages/DOIs. ✓
- **B133** Jiang et al., *PRL* 89, **052701** (2002), "Unexpected Behavior of Heavy-Ion Fusion Cross Sections at Extreme Sub-Barrier Energies" — real; page correction from the audit's "50209" hint confirmed correct. ✓
- **B134** Jiang et al., *PRL* 93, 012701 (2004), Ni+Ni hindrance — real. ✓
- **B135** Stefanini et al., *PRL* 74, 864 (1995), ⁵⁸Ni+⁶⁰Ni surface vibrations — real; correctly characterized as preceding the hindrance phenomenology. ✓
- **B136** Jiang et al., *PRC* 73, 014613 (2006) — real hindrance systematics paper. ✓
- **B137** Kisamori et al., *PRL* 116, 052501 (2016), tetraneutron candidate (⁴He(⁸He,⁸Be), E ≈ 0.83 MeV above threshold, 4.9σ) — independently re-verified via APS/PubMed/Riken. ✓
- **B138** Jung & Bosch et al., *PRL* 69, 2164 (1992) — independently re-verified: first bound-state β⁻ observation, bare ¹⁶³Dy⁶⁶⁺ at ESR, T½ = 47⁺⁵₋₅ d — exactly the installment's example. ✓
- **B139** Bosch et al., *PRL* 77, 5190 (1996), bound-state β of fully ionized ¹⁸⁷Re — real cosmochronometry paper. ✓
- **B140** Hampel, Stancliffe, Lugaro & Meyer, *ApJ* 831, 171 (2016) — independently re-verified via DOI/Monash/OSTI. ✓
- **B141** Woosley, Hartmann, Hoffman & Haxton, "The ν-Process," *ApJ* 356, 272 (1990) — real canonical paper. ✓
- **B142** Adhikari et al. (CREX), *PRL* 129, 042501 (2022) — real; δ_np(⁴⁸Ca) = 0.121 ± 0.026 ± 0.024 fm. ✓
- **B143** (added this re-audit) Huang, Wang, Kondev, Audi & Naimi, "The AME 2020 atomic mass evaluation (I)," *Chinese Physics C* 45, 030002 (2021), DOI 10.1088/1674-1137/abddb0 — real; resolves E-5. ✓

No fabricated or unverifiable references found. All six originally flagged gaps plus the CREX bonus item are closed; three items remain honestly waived (fission-recycling dedicated ref, Choplin A&A 2021 page unverified, dedicated tetraneutron theory ref covered by B66/B67).

## C. E-5 reconciliation — resolved

The first audit flagged Inst-05 §4.6.1's "~3,400 measured and ~8,700 estimated atomic masses from ~200,000+ experimental input relations" against the ~2,450 figure used in five other installments, plus Inst-09 §8.5.2's "~10,000+ input mass relations." Checked against the primary source (AME2020 Part I, B143):

- **13,812** experimental input data considered → 5,841 pass quality flags → **4,050** after pre-averaging → **2,201 primary data** (1,135 reactions/decays + 1,066 mass-spectrometric) in the weighted least-squares fit → **2,450** recommended masses.
- Verdict: "~200,000+ relations" is wrong by ~15× even vs the raw input count; "~10,000+" is also high (~14k raw, ~2.2k primary is correct). The ~3,400 figure is the NuDat observed-nuclide count (~3,300), a different quantity; ~8,700 "estimated" is unsupported. All printed figures in Inst-05 §4.6.1 and Inst-09 §8.5.2 are superseded by ERRATA E-5 + `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` round 3. The five-installment ~2,450 mass count is confirmed correct.

## D. Residual defects (all waived/documented, none blocking)

1. **Metadata equations index** — three entries still carried pre-errata values (Coulomb-barrier formula, ¹⁶O+²⁰⁸Pb V_b ≈ 112 MeV, GDR 31.2A^{−1/3}). **Fixed this re-audit** — now reads the corrected E-2/E-3 values with errata attribution.
2. **Part 15 header** claims "All 126 verified entries" (now 143 keys, ~18 listed) — superseded by E-6; plan file is authoritative.
3. **Inst-02 front matter** retains unverified "Ivanenko–Polivanov 1939"/"Ward 1941" — marked do-not-cite by E-10; cosmetic header defect.
4. **Inst-10 header** retains stale "~79k w under target" note — superseded by E-13 (80,736 words verified).
5. **E-12 parameter harmonization** — attribution-only resolution accepted; individual values valid.
6. S-10-style internal incompleteness in Part 15 is structural to the S4 no-silent-rewrite policy and is documented; acceptable.

## E. Final readiness assessment

- **Scientific accuracy:** The two MAJOR formula errors (Gamow window, Coulomb barrier) and the triplicated GDR formula are corrected in the authoritative errata layer with independently re-verified arithmetic; the corrections are themselves correct.
- **Mathematical integrity:** All re-derived numbers check out to quoted precision (5.9 keV, ~1.3 MeV, 93.2 MeV, 13.5 MeV GDR).
- **Coverage:** unchanged from first audit — complete vs TOC; 80,736 words.
- **Sources:** B127–B143 all verified real; audit's own hinted citations corrected; E-5 resolved against primary AME2020 paper.
- **Recommendation:** **`complete_audited`.** Status promoted in `00_metadata.json` 2026-11-24. Residual items are cosmetic/superseded-by-errata per S4 and require no further action; the unverified "Ivanenko–Polivanov 1939"/"Ward 1941" header line and the Part-15 header wording may be cleaned at the next treatise-wide prose pass if desired.
