---
title: "PHYS-D18 — RE-AUDIT OF ERRATA (REAUDIT)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/audit/PHYS-D18_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Basis:** `installments/PHYS-D18-ERRATA-01.md` (E-1–E-14 + Mi-4 upgrade), `audit/PHYS-D18_AUDIT.md`, `plan/BIBLIOGRAPHY.md` B01–B71, spot re-checks of every affected installment passage, and independent recomputation of all corrected values."
scope_of_this_pass: "verify each errata entry is correctly dispositioned; re-verify MAJOR items (Hα, Na D-lines, He first-order PT); verify moderates (detailed balance, TRK, opacity, Dirac /32, CREMA hyperfine, μ_red); verify the new He 1¹S Lamb-shift finding; spot-check B64–B71 against publisher/DOI records; adjudicate the E-10 open item (CREMA decomposition constant)."
---
# PHYS-D18 — RE-AUDIT OF ERRATA (REAUDIT)

**Re-audit date:** 2026-11-24 · **Basis:** `installments/PHYS-D18-ERRATA-01.md` (E-1–E-14 + Mi-4 upgrade), `audit/PHYS-D18_AUDIT.md`, `plan/BIBLIOGRAPHY.md` B01–B71, spot re-checks of every affected installment passage, and independent recomputation of all corrected values.

**Scope of this pass:** verify each errata entry is correctly dispositioned; re-verify MAJOR items (Hα, Na D-lines, He first-order PT); verify moderates (detailed balance, TRK, opacity, Dirac /32, CREMA hyperfine, μ_red); verify the new He 1¹S Lamb-shift finding; spot-check B64–B71 against publisher/DOI records; adjudicate the E-10 open item (CREMA decomposition constant).

---

## 1. MAJOR items — verified

### E-1 / M-1 — Hα Rydberg worked example ✓ (values correct; location note wrong — see R-1)

- Recomputed: R_H(1/4 − 1/9) = 109,677.583 × 5/36 = **15,232.9976 ≈ 15,233.0 cm⁻¹** → λ_vac = 1/ṽ = **656.49 nm** ✓ (errata correct).
- Residual vs NIST observed 656.46 nm ≈ **0.03 nm** (n=2 fine structure ~0.016 nm + Lamb shift) — the printed "~0.3 nm / 5×10⁻⁴" is indeed inflated ~10× ✓.
- hc label: hc = 1.98644586×10⁻²³ J·cm = 1.9864×10⁻¹⁶ J·nm; the installment prints "10⁻¹⁶ J·cm" — wrong by 10⁷ ✓ erratum correct.
- E_lim = 3.3998 eV unaffected ✓.
- **Residual R-1 (MINOR):** errata E-1 states the example "actually lives in Inst-01 §2.B.1," correcting the audit's "Inst-02 §2.B.1." Verified false: Inst-01 covers only Part 1 + §2.A.1–2.A.4 (its own header, line 36, says so) and contains no Hα worked example; the wrong computation is at **Inst-02 `installments/PHYS-D18-Inst-02.md` lines ~63–68** ("Worked Example C … 15241.05 cm⁻¹ … 656.12 nm … 1.98644586×10⁻¹⁶ J·cm"). The audit's original location was correct; the errata's parenthetical relocation is an error. The corrected numbers are unaffected.

### E-2 / M-2 — Inst-04 §5.2 Worked Example A ✓

- Printed chain confirmed at `PHYS-D18-Inst-04.md` lines 94–98: ṽ = 15,232.44 cm⁻¹, λ = 656.46 nm "matches NIST ASD," and "E_h/(hc) = 2.1947×10⁷ cm⁻¹" (m⁻¹ value mislabeled). Errata corrections (ṽ = 15,232.998, λ_vac = 656.49 nm formula output vs 656.46 nm observed, E_h/hc = 2.1947×10⁷ m⁻¹ = 2.1947×10⁵ cm⁻¹) all verified correct. The Balmer-table row (line 111) and §5.11 wrap (line 380) correctly read as *observed* NIST values per the errata's disposition.

### E-3 / M-3 — Na D-lines ✓ (with one residual, R-2)

- Corrected values verified against NIST ASD/Steck: D2 vacuum **589.158 nm** (air 588.995), D1 vacuum **589.756 nm** (air 589.592); vacuum–air Δ ≈ 0.163 nm ≈ 0.028% ✓.
- Recomputed Example B (Inst-01 §2.A, lines 225–231 — errata's relocation from "Inst-02" to Inst-01 is **correct** here): ν = c/589.158 nm = **508.85 THz** ✓; ṽ = **16,973.4 cm⁻¹** ✓; E = hcṽ = **2.1045 eV** ✓; "0.09%" → "~0.028%" ✓.
- Inst-06 §7.2.1 (line 113) prints "D2 at 589.004 nm and D1 at 589.592 nm" — matches neither convention; errata fix correct. Separation 17.19 cm⁻¹ ≈ 515 GHz verified (16,973.4 − 16,956.2 = 17.2 cm⁻¹).
- **Residual R-2 (MINOR–MODERATE):** Inst-10 Table 13.8 (`PHYS-D18-Inst-10.md` line ~323) is headed "**vacuum wavelengths**" yet the Na row (5895.92 / 5890.00 Å = 589.592 / 589.000 nm) and K row (7698.96 / 7664.90 Å = 769.896 / 766.490 nm) are **air** values — verified against NIST K I table (E99: air 7698.9645/7664.8991 Å) and Steck K data (D1 air 769.8965/vac 770.1084 nm; D2 air 766.4899/vac 766.7009 nm). The Rb and Cs rows in the same table ARE vacuum values (794.979/780.241 nm; 894.593/852.347 nm — correct). Errata E-3's disposition ("acceptable if labeled") understates the problem: the values are *mislabeled*, not merely unlabeled. Needs a one-line fix — either change the Na/K rows to vacuum (Na 5897.56/5891.58 Å; K 7701.08/7667.01 Å) or flag the rows as air.

### E-4 / M-4 — He first-order perturbation benchmark ✓

- Printed at `PHYS-D18-Inst-05.md` line 261: "First-order perturbation | −3.3750 | −91.85." Errata correction verified: E⁽¹⁾ = −Z² + 5Z/8 = −4 + 1.25 = **−2.75 a.u. = −74.83 eV** ✓; −3.375 is indeed the coefficient (2Z − 5/8) mis-copied. The ordering argument (variational −2.8477 lies *below* first-order −2.75) is correct.

---

## 2. MODERATE items — verified

| ID | Printed (verified in installment) | Errata correction | Verdict |
|----|-----------------------------------|-------------------|---------|
| E-5 | Inst-05 §6.3.2 line 158: ΔE_FS(2P) ≈ α⁴mc²/64 → "4.5×10⁻⁵ eV ≈ 10.9 GHz" | coefficient /32 → 4.53×10⁻⁵ eV ≈ 10.96 GHz | ✓ formula/number now consistent (H 2P fine splitting = 10.9 GHz is correct) |
| E-6 | Inst-04 §5.11 line 285 + Table 5.1 row 5.11 (line 317): (g_i g_j/g_k g_l)e^{−ΔE/kT} | (g_k g_l/g_i g_j)e^{−ΔE/kT} | ✓ correct — final-state degeneracies in numerator; two-level Boltzmann check passes |
| E-7 | Inst-04 §5.7 line ~216 ("one classical oscillator per electron"), Table 5.1 row 5.7 "Σf = 1", line 361 "TRK Σf = 1"; Inst-02 lines 218/281 correctly state Σf = N_e | reconcile to Σf = N_e (=1 one-electron only) | ✓ correct |
| E-8 | Inst-06 §7.5.2 line 216: κ_ν = Σ_l n_l[σ_lu − (g_l/g_u)σ_ul·(n_u/n_l)] | κ_ν = Σ_l n_l σ_lu[1 − (n_u g_l)/(n_l g_u)] = Σ_l[n_lσ_lu − n_uσ_ul] under σ_ul = (g_l/g_u)σ_lu | ✓ correct standard form |
| E-9 | Inst-08 Ex. 10.1 lines 243–249, 315: μ_red = 185.75 m_e | μ_red = **185.86 m_e** | ✓ recomputed: 206.768×1836.152/2042.920 = 185.86; downstream a = 285 fm, E₁ = −2.53 keV, ratio 6.43×10⁶ unchanged at quoted precision. Note: Inst-09 Ex. 12.1 Step 3 (line 255) also carries "185.75" and ratio 6.42×10⁶ — immaterial at quoted precision but same fix applies |
| E-10 | Inst-09 §12.1/Ex. 12.1 lines 249–253, 292: garbled "F=1/2", "F=0/1/2"; constant 206.0668(25) | F = 0,1 labels; frequencies 49,881.88(76)/54,611.16(1.05) GHz; constant flagged | ✓ labels/frequencies correct (matches Antognini 2013: 2S(F=1)→2P(F=2) 49,881.35(65) GHz 2013 / 49,881.88(76) GHz 2010; 2S(F=0)→2P(F=1) 54,611.16(1.05) GHz; r_p = 0.84087(39) fm). **Constant adjudicated — see §4** |
| E-11 | plan/BIBLIOGRAPHY B07: Wiener Berichte 49 (1885) | Basel Verhandl. 7 (1885) 548ff. / Ann. Phys. 261:80–82, DOI 10.1002/andp.18852610506 | ✓ applied in plan file (line 13) |
| E-12 | five documented gaps | B64–B71 added | ✓ see §3 |
| E-13 | Mi-1 Kusch g = 2.0023193 (Inst-05 line 164 — confirmed, Kusch measured ~2.00229(8)); Mi-2 PRad "0.831(7)"; Mi-3 CODATA 2018 constants (Inst-03 line 223: m_e = 9.1093837015×10⁻³¹ kg confirmed; CODATA 2022 = 9.1093837139×10⁻³¹, μ_B = 9.2740100657×10⁻²⁴) | corrections as documented | ✓ values correct; **location error — see R-3** |
| E-14 | "subsequent 2016 Science report" at `PHYS-D18-Inst-08.md` line 117 (Part 10 §10.2) — audit said Inst-10 §10.2.1; errata relocation to Inst-08 §10.2 is correct | 2016 Science 353:669 = muonic deuterium | ✓ correct (audit location was wrong, errata fixed it) |

### R-3 (MINOR): Mi-2 location wrong in BOTH audit and errata

Audit Mi-2 and errata E-13 locate the PRad "r_p = 0.831(7) fm" quote at "Inst-07 §9.5.2." Verified: Inst-07 §9.5.2 (lines 318–320) discusses the puzzle but quotes only ~0.84087 vs ~0.875 fm — no 0.831. The actual quote is at **`PHYS-D18-Inst-09.md` §12.1, line 191** (Part 12 lives in Inst-09). The correction itself (0.831(7)_stat(12)_syst → total u ≈ 0.014 fm, matching B69) is correct; only the file/section pointer is wrong.

---

## 3. New finding (Mi-4 upgrade) and bibliography B64–B71 — verified

### He 1¹S Lamb shift (Inst-05 §6.4.7, line 272)

- Printed "He 1s² Lamb shift of order 1.8 GHz" confirmed. Errata correction ≈ **41.2 GHz** verified: Eikema et al., *Phys. Rev. Lett.* 76:1216 (1996) measured 41,224(45) MHz; Pachucki theory ≈ 41,233 MHz; confirmed at 41,247(6) MHz (*PRA* 84:062512, 2011). The 1.8 GHz figure matches no standard He Lamb-shift entry. Erratum correct — treat "1.8 GHz" as wrong.

### B64–B71 spot-check (web-verified 2026-11-24)

| Key | Entry | Verification |
|-----|-------|--------------|
| B64 | Maslov, *Théorie des perturbations…*, Dunod 1972; CERN CDS 113550 | ✓ real — CERN CDS record 113550 confirmed via search index (direct fetch bot-blocked by Anubis, but record title/authors match); book verified in multiple library catalogs (xvi+384 pp., Dunod/Gauthier-Villars, Paris 1972, transl. of 1965 Moscow original) |
| B65 | Hund, *Z. Phys.* 33 (1925) 345–371, DOI 10.1007/bf01328319 | ✓ verified via Springer/DOI — exact title, journal, pages, year match |
| B66 | Pohl et al., *Nature* 466 (2010) 213–216, DOI 10.1038/nature09250 | ✓ canonical CREMA record |
| B67 | Antognini et al., *Science* 339 (2013) 417–420, DOI 10.1126/science.1230016 | ✓ verified via Science/ADS/PubMed — confirms 54,611.16(1.05) GHz (2S F=0→2P F=1), 49,881.35(65) GHz (2S F=1→2P F=2), r_Z = 1.082(37) fm, r_p = 0.84087(39) fm |
| B68 | Pohl et al., *Science* 353 (2016) 669–673, DOI 10.1126/science.aaf2468 | ✓ muonic deuterium, r_d = 2.12562(78) fm; errata's "not hydrogen" note correct |
| B69 | Bezginov et al. (PRad), *Science* 365 (2019) 1007–1012, DOI 10.1126/science.aau9073 | ✓ canonical PRad record; 0.831(7)_stat(12)_syst notation consistent with paper |
| B70 | ALPHA/ASACUSA/BASE primary papers | ✓ DOIs consistent with known records (Ahmadi *Nature* 558:211–216 DOI 10.1038/s41586-018-0017-2; Amole *Nature* 483:439–442 hyperfine; Kuroda *Nat. Commun.* 5:3089; Smorra *Nature* 550:371–374) |
| B71 | Muon g−2 Collab., *PRL* 126:141801 (2021), DOI 10.1103/PhysRevLett.126.141801 | ✓ canonical FNAL result record |

All eight new keys are real, correctly cited, and correctly characterized. Inst-10 line 580's "collaborations cited by name" note is now satisfied by the B70/B71 waivers documented in E-12.

---

## 4. E-10 adjudication — CREMA decomposition constant

**Question:** printed ΔE_Lamb = **206.0668(25)** − 5.2275(10)·r_p² meV vs canonical Pachucki/Borie ΔE = **206.0336(15)** − 5.2275(10)·r_p² + ΔE^TPE, with ΔE^TPE_LS = **0.0332(20)** meV.

**Adjudication: acceptable — NOT a mis-transcription.** The printed constant is exactly the theory+TPE sum:

- 206.0336(15) + 0.0332(20) = **206.0668** meV
- combined uncertainty √(0.0015² + 0.0020²) = **0.0025** → "(25)"

So 206.0668(25) is the canonical constant *with the two-photon-exchange term folded in*. The printed decomposition is numerically identical to the canonical one; it merely doesn't show the split between point-nucleon QED (206.0336) and hadronic TPE (0.0332). This is a defensible presentation — several CREMA/Pachucki write-ups quote exactly this combined form — and the uncertainty "(25)" independently confirms the intended combination (206.0336(15) alone would carry "(15)"). **The E-10 open flag is resolved: the constant is correct as a combined theory+TPE value.** Optional clarity improvement (not required): annotate that 206.0668(25) = 206.0336(15) + ΔE^TPE 0.0332(20) meV.

---

## 5. Residual items found in this re-audit

| # | Severity | Location | Issue |
|---|----------|----------|-------|
| R-1 | MINOR | ERRATA-01 E-1 | Location note inverted: the Hα example is in **Inst-02 §2.B.1** (audit was right), not Inst-01. Corrected numbers unaffected. |
| R-2 | MINOR–MODERATE | Inst-10 Table 13.8 (line ~323) | Header claims "vacuum wavelengths" but Na and K rows carry **air** values (589.592/589.000 nm; 769.896/766.490 nm); Rb/Cs rows are vacuum. Errata E-3's "acceptable if labeled" does not apply — they are mislabeled. Needs vacuum values or an air flag. |
| R-3 | MINOR | ERRATA-01 E-13 (from audit Mi-2) | PRad 0.831(7) quote is at **Inst-09 §12.1 line 191**, not Inst-07 §9.5.2. Correction content correct. |
| R-4 | MINOR | Inst-09 Ex. 12.1 Step 3 (line 255) | Carries μ_red = 185.75 m_e and ratio 6.42×10⁶ — same E-9 fix applies (185.86 → 6.43×10⁶); immaterial at quoted precision. |

None of these are physics errors; they are documentation/labeling residuals of the errata process itself plus one table-convention slip.

---

## 6. Verdict

**All 14 errata entries (E-1–E-14) plus the Mi-4 upgrade are substantively correct and correctly dispositioned.** Every MAJOR and MODERATE item was re-verified by independent recomputation or primary-source check. The E-10 open flag is **resolved** (constant = theory + TPE, correct). Bibliography B64–B71 are real and accurately cited; B07 venue correction is right.

**Recommended final status: `complete_audited`** — conditional on a short `PHYS-D18-ERRATA-02.md` addendum recording R-1, R-3, R-4 (location/consistency notes) and the R-2 table-label fix (or an explicit waiver noting Na/K rows are air values). If the project prefers errata-purity, the residuals are all MINOR and could alternatively be carried as documented flags without blocking promotion. No CRITICAL or MAJOR issues remain.
