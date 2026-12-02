---
title: "PHYS-D18 — ERRATA INSTALLMENT 01 (Dated Corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
installment: "ERRATA-01 · **Date applied:** 2026-11-24 · **Basis:** `audit/PHYS-D18_AUDIT.md` (E-1–E-14, Mo-1–Mo-7, Mi-1–Mi-5) and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Standard:** STANDARDS_ADDENDUM S4 — corrections are recorded here as dated notes; **no installment prose was silently rewritten**. Where an installment's printed number is wrong, the correct value and derivation/verification are given below; a future re-audit may elect to patch the affected passages with inline pointers to this file."
---
# PHYS-D18 — ERRATA INSTALLMENT 01 (Dated Corrections)

**Installment:** ERRATA-01 · **Date applied:** 2026-11-24 · **Basis:** `audit/PHYS-D18_AUDIT.md` (E-1–E-14, Mo-1–Mo-7, Mi-1–Mi-5) and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Standard:** STANDARDS_ADDENDUM S4 — corrections are recorded here as dated notes; **no installment prose was silently rewritten**. Where an installment's printed number is wrong, the correct value and derivation/verification are given below; a future re-audit may elect to patch the affected passages with inline pointers to this file.

Each entry gives: **location** → **printed claim** → **correction** → **derivation/verification** → **evidence level** → **source**.

---

## E-1 — Inst-01 `installments/PHYS-D18-Inst-01.md` §2.B.1 Worked Example C (audit M-1, B-1)

*(Audit text attributes this example to "Inst-02 §2.B.1"; the Hα Rydberg worked example actually lives in Inst-01 §2.B.1.)*

- **Printed:** ṽ = R_H(1/4 − 1/9) = 109,677.583 × 5/36 = **15,241.05 cm⁻¹**; λ_vac = 1/ṽ = **656.12 nm**; residual vs NIST ≈ 0.3 nm (~5×10⁻⁴) attributed to fine structure; also "hc = 1.98644586 × 10⁻¹⁶ J·cm"; E_lim = 3.3998 eV (correct value).
- **Correction:** 109,677.583 × 5/36 = **15,232.9976 ≈ 15,233.0 cm⁻¹** (the printed 15,241.05 corresponds to R ≈ 109,735.6 cm⁻¹, essentially R_∞ — the reduced-mass value was not actually used). λ_vac = 1/15,232.998 = 6.5649×10⁻⁵ cm = **656.49 nm**. The true spin-free-Rydberg residual vs the observed NIST vacuum wavelength (656.46 nm, the strong fine-structure component) is **~0.03 nm** — of order the n = 2 fine-structure splitting (~0.016 nm) plus Lamb shift — not ~0.3 nm. The printed "~5×10⁻⁴" residual is inflated ~10×.
- **Unit label:** hc = 1.98644586×10⁻²³ J·cm = 1.98644586×10⁻¹⁶ J·nm (J·cm with exponent 10⁻¹⁶ is wrong by 10⁷).
- **Evidence:** Level A (CODATA 2022 R_H; NIST ASD H I levels). **Source:** [D18-B46, D18-B47]. E_lim = 3.3998 eV, λ_lim = 364.60 nm, and all other parts of the example are unaffected and correct.


![PHYS-D18 Atomic Physics: Bohr levels E_n=−13.6/n² eV & series wavelengths](assets/plots/bohr_levels.png) <!-- asset:PHYS-D18-bohr_levels.png -->
## E-2 — Inst-04 `installments/PHYS-D18-Inst-04.md` §5.2 Worked Example A (audit M-2, B-1)

- **Printed:** ṽ = 15,232.44 cm⁻¹; λ = 656.46 nm claimed to "match NIST ASD"; "E_h/(hc) = 2.1947×10⁷ cm⁻¹".
- **Correction:** ṽ = 109,677.58 × 5/36 = **15,232.998 cm⁻¹** (15,232.44 is an arithmetic slip); λ_vac = 1/15,232.998 = **656.49 nm** — this is the Rydberg-formula (spin-free) output. The value 656.46 nm is the **observed** NIST vacuum wavelength of the strong Hα component (fine-structure/Lamb-shift shifted); the ~0.03 nm difference is exactly the residual the text was trying to illustrate — the formula output and the observed line are different objects and should be labeled as such. Note also 1/15,232.44 = 656.51 nm, so the printed chain is internally inconsistent. "E_h/(hc) = 2.1947×10⁷ cm⁻¹" is wrong by 10² in units: E_h/hc = 2.1947×10⁷ **m⁻¹** = 2.1947×10⁵ **cm⁻¹** (= 2R_∞, correct).
- **Affected downstream line:** the §5.2 series table row "Balmer | 2 | 656.46 nm (Hα)" is fine as the *observed* wavelength; it should be read as NIST-observed, not as the worked-example output. The §5.11-era line "Hα λ_vac = 656.46 nm" in the Part-5 wrap is likewise the observed value.
- **Evidence:** Level A. **Source:** [D18-B46, D18-B47].

## E-3 — Sodium D-line wavelengths (audit M-3)

**Locations:** Inst-01 §2.A worked Example B (audit text said "Inst-02 Example B" — it is in Inst-01) and Inst-06 §7.2.1; also Inst-10 Table (line ~325) uses air values without flagging.

- **Correct values (NIST ASD / Steck Na data):** D2 (3s ²S₁/₂ → 3p ²P₃/₂): **air 588.995 nm, vacuum 589.158 nm**; D1 (→ ²P₁/₂): **air 589.592 nm, vacuum 589.756 nm**. Vacuum–air difference at 589 nm ≈ 0.163 nm ≈ **0.028%** (not 0.09%).
- **Inst-01 Ex. B printed:** "λ_air ≈ 588.995 nm (vacuum λ ≈ 589.592 nm)" — the 589.592 is D1's *air* wavelength, convention-mixed. Correct vacuum D2 = 589.158 nm. Recomputed: ν = c/λ = **508.85 THz** (printed 508.5); ṽ = **16,973.4 cm⁻¹** (printed 16,960.6); E = hcṽ = 3.3717×10⁻¹⁹ J = **2.1045 eV** (printed 2.1044 eV was only accidentally near-correct because it used the wrong ṽ). The "0.09% air–vacuum error" claim should read ~0.028% (0.163 nm / 589 nm); using λ_air = 588.995 nm gives E ≈ 2.1051 eV, a ~0.028% error.
- **Inst-06 §7.2.1 printed:** "D2 at 589.004 nm and D1 at 589.592 nm" — 589.004 matches neither convention (air D2 = 588.995; vacuum D2 = 589.158); 589.592 is D1 *air*. If vacuum is intended: D2 = 589.158, D1 = 589.756; if air: D2 = 588.995, D1 = 589.592 — flag the convention. The quoted separation 17.19 cm⁻¹ ≈ 515 GHz is correct (vacuum: 16,973.4 − 16,956.2 = 17.2 cm⁻¹).
- **Inst-10 Na table row:** 5895.92 Å / 5890.00 Å are air wavelengths — acceptable if labeled; vacuum pair is 5897.56/5891.58 Å.
- **Evidence:** Level A. **Source:** [D18-B47]; NIST ASD Na I; Steck, Na D-line data (D1 588.9950/589.7559 nm air/vacuum; D2 588.9950/589.1583 nm air/vacuum — note both air values are often quoted to 3 decimals; the vacuum values are what matter here).

## E-4 — Inst-05 §6.4.6 helium benchmark table (audit M-4, B-7)

- **Printed:** first-order perturbation row "−3.3750 a.u. = −91.85 eV".
- **Correction:** first-order perturbation theory for He with hydrogenic Z = 2 orbitals plus the ⟨1/r₁₂⟩ = 5Z/8 = 1.25 a.u. repulsion gives E⁽¹⁾ = −Z² + 5Z/8 = −4 + 1.25 = **−2.75 a.u. = −74.83 eV**. The printed −3.375 is the coefficient (2Z − 5/8) mis-copied as an energy. The variational result −2.8477 a.u. = −77.48 eV is unaffected and correct, but note the ladder ordering: variational (−2.8477) is *below* first-order PT (−2.75), as it must be — the corrected row restores the monotone approach to the exact −2.9037.
- **Evidence:** Level A (analytic). **Source:** [D18-B33, D18-B38].

## E-5 — Inst-05 §6.3.2 Dirac 2P splitting coefficient (audit Mo-1, B-6)

- **Printed:** "ΔE_FS(2P) ≈ (α⁴mc²/64)" followed by "≈ 4.5×10⁻⁵ eV ≈ 10.9 GHz".
- **Correction:** for n = 2 the coefficient is **α⁴mc²/32** (from the (Zα)²/n [1/(j+½) − 3/(4n)] expansion at j = 3/2): ΔE = (α⁴mc²/32) = 4.53×10⁻⁵ eV ≈ **10.96 GHz** — i.e., the quoted *number* was right and the *formula* was off by a factor of 2. (α⁴mc² = 2.836×10⁻⁹ × 511 keV = 1.4497 eV; /32 = 4.53×10⁻⁵ eV.)
- **Evidence:** Level A. **Source:** [D18-B20, D18-B33].

## E-6 — Inst-04 §5.11 detailed-balance degeneracy ratio (audit Mo-2, B-3)

- **Printed:** k_{ij→kl}/k_{kl→ij} = (g_i g_j / g_k g_l) exp(−ΔE/k_BT), ΔE = E_k + E_l − E_i − E_j.
- **Correction:** the degeneracy ratio is inverted. Microscopic reversibility requires the **product-channel (final-state) degeneracies in the numerator**: k_{ij→kl}/k_{kl→ij} = (g_k g_l / g_i g_j) exp(−ΔE/k_BT). Sanity check in the two-level limit (i,j ⇌ k,l with g_i = g_j = 1): equilibrium demands N_i N_j k_{ij→kl} = N_k N_l k_{kl→ij}; substituting Boltzmann populations N_k/N_i = e^{−ΔE/kT} reproduces the corrected ratio only with the final-state degeneracies upstairs.
- **Evidence:** Level A. **Source:** [D18-B32, D18-B36].

## E-7 — TRK sum-rule inconsistency (audit Mo-3, B-4)

- **Locations:** Inst-02 §3.3.2 (correct: Σf = N_e) vs Inst-04 §5.7, §5.4 equation catalog, and Table 5.1 row 5.7 ("Σf = 1 — one classical oscillator per electron").
- **Correction:** reconcile by stating the general rule: **Σ_i f_{ij} = N_e** — the sum over final states from any initial level i of an N-electron atom equals the number of electrons (the Thomas–Reiche–Kuhn sum rule). The value Σf = 1 applies only to a **one-electron** atom (or per active electron in a single-valence approximation). Table 5.1 row 5.7 and the Inst-04 §5.7 prose should read Σf = N_e (= 1 for hydrogen); the Inst-02 §3.3.2 statement is already correct.
- **Evidence:** Level A. **Source:** [D18-B57] (Reiche–Thomas 1925; Kuhn 1925); [D18-B31, D18-B36].

## E-8 — Inst-06 §7.5.2 opacity stimulated-emission term (audit Mo-4, B-5)

- **Printed:** κ_ν = Σ_l n_l [σ_lu(ν) − (g_l/g_u) σ_ul(ν) · (n_u/n_l)] = n_l σ_lu − n_u σ_ul (g_l/g_u).
- **Correction:** with σ_ul = (g_l/g_u)σ_lu (the standard Einstein relation between absorption and stimulated-emission cross sections), the stimulated-emission correction carries **no extra degeneracy factor**: κ_ν = Σ_l n_l σ_lu(ν) [1 − (n_u g_l)/(n_l g_u)] = Σ_l [n_l σ_lu − n_u σ_ul]. Equivalently, if σ_ul is redefined as the *per-lower-level* stimulated rate coefficient, the (g_l/g_u) factor must be dropped from the printed expression. State the cross-section convention explicitly.
- **Evidence:** Level A. **Source:** [D18-B31, D18-B36].

## E-9 — Inst-08 Worked Example 10.1 muonic-H reduced mass (audit Mo-5, B-8)

- **Printed:** μ_red = (206.768 × 1836.152)/(206.768 + 1836.152) = **185.75 m_e**.
- **Correction:** numerator 379,657.4; denominator 2,042.920 → μ = **185.86 m_e**. Downstream results unchanged at quoted precision: a = a₀/185.86 = 2.849×10⁻¹³ m = **285 fm**; E₁ = −13.598 × 185.86 = −2527.5 eV ≈ **−2.53 keV**; finite-size ratio (185.86/0.99946)³ ≈ (185.96)³ ≈ **6.43×10⁶ ≈ 6.4×10⁶**. Also repeated in Inst-08's "NEW WORKED EXAMPLES" header note and any §10.2 summary line carrying 185.75.
- **Evidence:** Level A (arithmetic). **Source:** [D18-B46].

## E-10 — Inst-09 §12.1 / Worked Example 12.1 CREMA hyperfine labels + decomposition constant (audit Mo-6, B-2-era)

- **Printed:** "ν(2S F=1/2 → 2P F=2 3/2) = 49881.88(76) GHz" and "ν(2S F=0/1/2 → 2P F=1/2 3/2) = 54611.16(1.05) GHz"; decomposition "ΔE_Lamb = 206.0668(25) − 5.2275(10)·r_p² meV".
- **Correction (labels):** in muonic hydrogen the hyperfine quantum number F is the total of the muon and proton spins (both ½), so **F = 0 or 1 only** — "F = 1/2" does not exist. In the CREMA notation of Antognini et al. 2013 (Science 339:417, [D18-B67]), the transitions are written 2S^{F=1}_{J=1/2} → 2P^{F=2}_{J=3/2} (the "triplet" F = 1 transition; 49,881.35(65) GHz — 49,881.88(76) GHz is the original 2010 Pohl et al. value, [D18-B66]) and 2S^{F=0}_{J=1/2} → 2P^{F=1}_{J=3/2} (the "singlet" F = 0 transition; 54,611.16(1.05) GHz). Corrected labels: **2S(F=1) → 2P(F=2)** at 49,881.88(76) GHz (2010) / 49,881.35(65) GHz (2013) and **2S(F=0) → 2P(F=1)** at 54,611.16(1.05) GHz.
- **Correction (constant):** the canonical Pachucki/Borie decomposition of the μH 2S–2P Lamb shift is ΔE_LS^th = **206.0336(15) − 5.2275(10)·r_p² + ΔE^TPE_LS, with ΔE^TPE_LS = 0.0332(20) meV** (arXiv:1104.xxxx review; Antognini slides; reproduced in Borie & Pachucki tables). The printed 206.0668(25) meV does not match the canonical 206.0336(15) meV; it may be a mis-transcription of an older (2010-era) theory number. **Flag for author verification against Pachucki's table before the next revision** — treat as MODERATE-unresolved rather than silently asserting a replacement.
- **Evidence:** Level A for labels/frequencies (primary papers); Level B for the decomposition-constant discrepancy. **Source:** [D18-B66, D18-B67, D18-B68].

## E-11 — plan/BIBLIOGRAPHY.md B07 Balmer 1885 venue (audit Mo-7)

- **Printed:** *Wiener Berichte* 49 (1885), 764–766.
- **Correction (applied in plan file):** the note was presented to the Naturforschende Gesellschaft, Basel, Nov. 1884; printed in *Verhandl. d. Naturforsch. Ges. zu Basel* 7 (1885), p. 548 ff.; reprinted in *Annalen der Physik und Chemie* (4) 261 (1885), **80–82, DOI: 10.1002/andp.18852610506**. The Wiener Berichte citation was not confirmed by audit or by this errata pass — treat as unverified/erroneous.
- **Evidence:** Level A (Wiley/ADS records verified 2026-11-24). **Source:** [D18-B07 corrected].

## E-12 — Bibliography gaps B64–B71 (audit §D item 5)

- **Action taken:** five documented gaps closed with verified entries — **B64** Maslov 1972 monograph (CERN CDS verified); **B65** Hund 1925 *Z. Phys.* 33:345–371 (DOI 10.1007/bf01328319); **B66–B68** CREMA Pohl 2010 *Nature* 466:213; Antognini 2013 *Science* 339:417; Pohl 2016 *Science* 353:669 (muonic **deuterium** — see E-14); **B69** PRad Bezginov et al. *Science* 365:1007–1012 (DOI 10.1126/science.aau9073); **B70** primary collaboration papers (ALPHA Ahmadi et al. *Nature* 558:211–216 and 578:375–384; ALPHA Amole et al. *Nature* 483:439–442; ASACUSA Kuroda et al. *Nat. Commun.* 5:3089; BASE Smorra et al. *Nature* 550:371–374); **B71** Muon g−2 Collab. *PRL* 126:141801 (2021).
- **Waivers:** collaboration-name citations in the prose may continue; the B-keys now exist for upgrade. No remaining unverified gap from the audit list.
- **Evidence:** Level A (publisher/DOI records verified 2026-11-24). **Source:** `plan/BIBLIOGRAPHY.md` B64–B71.

## E-13 — Constants/attribution minors (audit Mi-1, Mi-2, Mi-3)

- **Mi-1 (Inst-05 §6.3.2):** g = 2.0023193 attributed to Kusch 1947–48. Kusch measured g ≈ 2.00229(8); 2.0023193(±) is the modern CODATA value. Correction: attribute the historical value to Kusch (~2.00229) and note the modern value separately. Level B (historical record).
- **Mi-2 (Inst-07 §9.5.2):** PRad r_p quoted as 0.831(7) fm. Published result: r_p = 0.831(7)_stat(12)_syst fm (Bezginov et al., *Science* 365:1007–1012, [D18-B69]) — total uncertainty ≈ **0.014 fm**, not 0.007 fm. Level A.
- **Mi-3 (Inst-03 §4.4.1 Worked Example B):** constants m_e = 9.1093837015×10⁻³¹ kg and μ_B = 9.2740100783×10⁻²⁴ J/T are CODATA **2018** values. CODATA **2022**: m_e = 9.1093837139×10⁻³¹ kg, μ_B = 9.2740100657×10⁻²⁴ J/T (μ_B also inherits α uncertainty). Differences ~10⁻⁹ relative — annotate or update. Level A. **Source:** [D18-B46].

## E-14 — Inst-08 §10.2 "subsequent 2016 Science report" (audit Mi-5)

- **Printed:** "CREMA collaboration, Pohl et al. 2010, 2013; subsequent 2016 Science report" (line ~117).
- **Correction:** the 2016 *Science* report (353:669–673, [D18-B68]) is the **muonic deuterium** measurement (r_d = 2.12562(78) fm), not muonic hydrogen. The hydrogen results are Pohl et al. *Nature* 466:213–216 (2010, [D18-B66]) and Antognini et al. *Science* 339:417–420 (2013, [D18-B67]). Suggest replacing "subsequent 2016 Science report" with "Antognini et al. 2013; muonic-deuterium extension Pohl et al. 2016".
- **Evidence:** Level A. **Source:** [D18-B66–B68].

## Additional errata found during verification (not in original audit list)

- **Mi-4 upgraded (Inst-05 §6.4.7):** "He 1s² Lamb shift of order 1.8 GHz" — the helium **1¹S ground-state** Lamb shift is ≈ **41.2 GHz** (Eikema et al., *Phys. Rev. Lett.* 76:1216 (1996) measured 41,224(45) MHz; theory 41,233(35) MHz; confirmed by *Phys. Rev. A* 55:1866 (1997) and *Phys. Rev. A* 84:062512 (2011) at 41,247(6) MHz). The 1.8 GHz figure matches no standard He Lamb-shift entry (the 2³S metastable QED contribution is ~4 GHz; the 2³S–2³P centroid Lamb shift ~2–3 GHz). **Treat 1.8 GHz as wrong; correct value ≈41.2 GHz for 1¹S.** Level A/B (experimental + Pachucki theory). If a different state was intended, the text should name it.

---

## Summary table

| ID | File / section | Correction class | Status |
|----|----------------|------------------|--------|
| E-1 | Inst-01 §2.B.1 Ex. C | ṽ = 15,233.0 cm⁻¹; λ_vac = 656.49 nm; residual ~0.03 nm; hc unit label | documented |
| E-2 | Inst-04 §5.2 Ex. A | ṽ = 15,232.998 cm⁻¹; λ_vac = 656.49 nm; 656.46 = observed NIST; E_h/hc = m⁻¹ | documented |
| E-3 | Inst-01 Ex. B; Inst-06 §7.2.1; Inst-10 table | Na D2 vac 589.158 / air 588.995; D1 vac 589.756 / air 589.592; ν = 508.85 THz; ṽ = 16,973.4; E = 2.1045 eV; ~0.028% | documented |
| E-4 | Inst-05 §6.4.6 table | first-order PT = −2.75 a.u. = −74.83 eV | documented |
| E-5 | Inst-05 §6.3.2 | α⁴mc²/64 → /32 | documented |
| E-6 | Inst-04 §5.11 (+Table 5.1 row 5.11) | degeneracy ratio (g_k g_l/g_i g_j) | documented |
| E-7 | Inst-04 §5.7/Table 5.1 row 5.7 | Σf = N_e (=1 one-electron only) | documented |
| E-8 | Inst-06 §7.5.2 | κ_ν stimulated-emission convention fix | documented |
| E-9 | Inst-08 Ex. 10.1 + headers | μ_red = 185.86 m_e | documented |
| E-10 | Inst-09 §12.1/Ex. 12.1 | hyperfine F = 0,1; 206.0668(25) flagged vs canonical 206.0336(15)+TPE | documented (constant needs author check) |
| E-11 | plan/BIBLIOGRAPHY B07 | venue corrected to Basel Verhandl. 7 (1885) 548ff./Ann. Phys. 261:80–82 | **applied to plan file** |
| E-12 | plan/BIBLIOGRAPHY | B64–B71 added (all verified 2026-11-24) | **applied to plan file** |
| E-13 | Inst-05/07/03 | Kusch g attribution; PRad total u ≈ 0.014 fm; CODATA 2022 constants | documented |
| E-14 | Inst-08 §10.2 | 2016 Science = muonic deuterium, not hydrogen | documented |
| Extra | Inst-05 §6.4.7 | He 1¹S Lamb shift ≈ 41.2 GHz, not ~1.8 GHz | documented |

**Re-audit readiness:** all MAJOR items (E-1–E-4) and MODERATE items (E-5–E-11, E-14, extra) are documented with corrected values; bibliography gaps closed or waived. `00_metadata.json` status remains `audited_with_flags` pending a re-audit pass.
