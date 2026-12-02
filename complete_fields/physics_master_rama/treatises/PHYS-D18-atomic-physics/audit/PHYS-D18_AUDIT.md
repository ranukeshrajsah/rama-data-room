---
title: "PHYS-D18 ATOMIC PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/audit/PHYS-D18_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` and STANDARDS_ADDENDUM S4 (auditor did not write the installments) · **Scope:** all 10 installments (Parts 1–15), `plan/` files, `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, MASTER_DIRECTIVE/BLUEPRINT/STANDARDS_ADDENDUM."
method: "full read of all installments; independent recomputation of every worked example and key numerical claim (CODATA 2022 constants, NIST ASD values, analytic checks); source verification of all `[D18-Bnn]` citation keys against `plan/BIBLIOGRAPHY.md` B01–B63; coverage check against `plan/TOC_AND_ALLOCATION.md`."
---
# PHYS-D18 ATOMIC PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` and STANDARDS_ADDENDUM S4 (auditor did not write the installments) · **Scope:** all 10 installments (Parts 1–15), `plan/` files, `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, MASTER_DIRECTIVE/BLUEPRINT/STANDARDS_ADDENDUM.

**Method:** full read of all installments; independent recomputation of every worked example and key numerical claim (CODATA 2022 constants, NIST ASD values, analytic checks); source verification of all `[D18-Bnn]` citation keys against `plan/BIBLIOGRAPHY.md` B01–B63; coverage check against `plan/TOC_AND_ALLOCATION.md`.

---

## A. Scientific accuracy report

### A.1 Verified-correct highlights (spot-checks that passed)

- **Inst-04 §5.2 Worked Example A (partial):** reduced-mass R_H = 109,677.58 cm⁻¹ ✓; Balmer limit ṽ = R_H/4 = 27,419.4 cm⁻¹ → 364.60 nm ✓; Lyman-α 121.567 nm ✓; all six series-limit wavelengths (91.18/364.6/820.4/1458/2280/3280 nm) ✓; series first lines ✓. **But the Hα line itself is wrong — see M-1.**
- **Inst-06 §7.5.4 Worked Example (Hα at 5778 K):** N₂/N₁ = 4·exp(−10.20/0.4979) = 5.07×10⁻⁹ ✓; N₃/N₂ = 2.25·exp(−1.89/0.4979) ≈ 0.051 ✓; Doppler FWHM Δν_D = 24.8 GHz = 0.0356 nm ✓; Saha constant ≈3×10⁹ cm⁻³ at 5778 K ✓ (independently recomputed). **This worked example is correct and is the best-executed numerical passage in the treatise.**
- **Inst-07 §8.5.4 Worked Example 8.1 (Sr clock chain):** ν_Sr = 429.228 THz → λ = 698.5 nm ✓; ν_Sr/ν_Cs = 46,695 ✓; u_ν = 13 mHz at u_c = 3×10⁻¹⁷ ✓; time error 2.6 ps/day ✓. All correct.
- **Inst-08 Worked Example 10.2 (Ar strong field):** E₀ = 2.74×10¹⁰ V/m = 0.053 a.u. ✓; U_p = 9.33·I·λ² = 5.97 eV ✓; γ = √(I_p/2U_p) = 1.15 ✓; HHG cutoff I_p + 3.17U_p = 34.7 eV → ~36 nm ✓; ATI plateau ~10U_p ≈ 60 eV ✓. All correct.
- **Inst-09 Worked Example 12.1 (CREMA proton radius):** ΔE_FS = 5.2275·(0.8409)² = 3.696 meV ✓; → 894 GHz ✓; dΔE/dr_p = 8.79 meV/fm ✓; δr_p = 3.6×10⁻⁵ fm statistical ✓; μH/eH finite-size ratio (185.9)³ = 6.42×10⁶ ✓; electronic-H counterpart 0.576 neV = 139 kHz ✓; independent |ψ_2S(0)|² check reproduces 5.7×10⁻¹⁰ eV ✓. The physics and arithmetic are correct; notation issues listed as Mo-6.
- **Inst-05 §6.4.6 helium variational example:** E(ζ) = ζ² − (2Z−5/8)ζ, ζ* = Z − 5/16 = 1.6875, E_min = −2.8477 a.u. = −77.48 eV ✓; HF −2.8617, exact −2.9037, correlation 0.042 a.u. ≈ 1.15 eV ✓ (standard Hylleraas benchmark values).
- **Constants:** a₀, E_h, R_∞, αc, ħ/E_h, 21-cm line 1420.40575177 MHz, μ_B, μ_B/h = 13.996 GHz/T, Cs definition 9,192,631,770 Hz, Sr/Yb/Al⁺ clock frequencies, GPS relativistic corrections (−7/+45 ≈ +38 μs/day) — all correct.

### A.2 Errors found — classified

**M-1 (MAJOR). Inst-02 §2.B.1 Worked Example C — Hα wavenumber is arithmetically wrong and misattributes the residual.** The text computes ṽ = R_H(1/4−1/9) = 15,241.05 cm⁻¹ with R_H = 109,677.583 cm⁻¹. Correct: 109,677.583 × 5/36 = **15,232.997 ≈ 15,233.0 cm⁻¹** (the printed value corresponds to R ≈ 109,735.6 cm⁻¹, i.e., essentially R_∞, not R_H). Consequently λ_vac = **656.49 nm**, not 656.12 nm. The claimed "~0.3 nm residual (~5×10⁻⁴) vs NIST 656.46 nm vacuum attributed to fine structure" is inflated by ~10×: the true spin-free Rydberg residual is ~0.03 nm (order the n=2 fine-structure splitting, ~0.016 nm plus Lamb shift). Same example: the constant is printed as "hc = 1.98644586×10⁻¹⁶ J·cm" — wrong units/exponent (hc = 1.9864×10⁻²³ J·cm = 1.9864×10⁻¹⁶ J·nm); E_lim = 3.3998 eV is correct only under the corrected value. **Correction:** recompute ṽ = 15,233.0 cm⁻¹ → λ = 656.49 nm; restate the residual as ~0.03 nm (fine structure + Lamb shift); fix the hc constant label. *Verification source:* NIST ASD Hα levels; R_H from CODATA.

**M-2 (MAJOR). Inst-04 §5.2 Worked Example A — Hα chain internally inconsistent and wrong.** Printed ṽ = 15,232.44 cm⁻¹ (correct 15,232.997); printed λ = 656.46 nm "matches NIST ASD" — but 1/15,232.44 = 656.51 nm, and the true formula output is 656.49 nm; 656.46 nm is the *observed* NIST vacuum wavelength (fine-structure shifted), not the Rydberg-formula value. Also "E_h/(hc) = 2.1947×10⁷ cm⁻¹" — the numeric value is in **m⁻¹**; in cm⁻¹ it is 2.1947×10⁵. **Correction:** ṽ = 15,233.0 cm⁻¹ → λ_vac = 656.49 nm; note explicitly that the ~0.03 nm difference from NIST 656.46 nm is the fine-structure/Lamb-shift residual (this is the point Inst-02's example was trying to make); fix the E_h/hc unit label.

**M-3 (MAJOR). Sodium D-line wavelengths are wrong or convention-mixed in two places.** Correct NIST/Steck values: **D2 (3s ²S1/2 → 3p ²P3/2): air 588.995 nm, vacuum 589.158 nm**; **D1 (→ ²P1/2): air 589.592 nm, vacuum 589.756 nm**.
- Inst-02 Example B: "vacuum λ ≈ 589.592 nm" for D2 — that is D1's *air* wavelength. Correct vacuum D2 = 589.158 nm. Consequences: ν = 508.85 THz (printed 508.5), ṽ = 16,973.4 cm⁻¹ (printed 16,960.6), and the printed E = 2.1044 eV is inconsistent with its own ṽ (which gives 2.1027 eV) — it is only accidentally near the true value 2.1045 eV. The "0.09% air–vacuum error" claim is inflated; the true air–vacuum difference at 589 nm is ~0.028% (0.163 nm).
- Inst-06 §7.2.1: "D2 at 589.004 nm and D1 at 589.592 nm" — 589.004 matches neither convention (air = 588.995); 589.592 is D1 *air*, inconsistent if vacuum is intended. The quoted separation 17.19 cm⁻¹ ≈ 515 GHz is correct.
**Correction:** use vacuum D2 = 589.158 nm, D1 = 589.756 nm (or air 588.995/589.592, flagged); recompute Example B consistently.

**M-4 (MAJOR). Inst-05 §6.4.6 benchmark table — first-order perturbation energy is wrong.** Table lists "First-order perturbation −3.3750 a.u. = −91.85 eV". Correct first-order result for He with hydrogenic Z = 2 orbitals plus ⟨1/r₁₂⟩ = 5Z/8 is E⁽¹⁾ = −Z² + 5Z/8 = **−2.75 a.u. = −74.83 eV**. (The printed −3.375 is the coefficient 2Z − 5/8 mis-copied as an energy.) The variational −2.8477 result is unaffected and remains correct, but the benchmark ladder is broken.

**Mo-1 (MODERATE). Inst-05 §6.3.2 — Dirac 2P fine-splitting coefficient off by factor 2.** "ΔE_FS(2P) ≈ (α⁴mc²/64)" gives 2.27×10⁻⁵ eV ≈ 5.5 GHz; the correct coefficient for n = 2 is **α⁴mc²/32** → 4.53×10⁻⁵ eV ≈ 10.96 GHz, which is the value the text itself quotes. Formula and number are inconsistent.

**Mo-2 (MODERATE). Inst-04 §5.11 — detailed-balance degeneracy factors inverted.** Printed k_{ij→kl}/k_{kl→ij} = (g_i g_j/g_k g_l)·exp(−ΔE/kT). Correct: (g_k g_l/g_i g_j)·exp(−ΔE/kT) — final-state (product-channel) degeneracies belong in the numerator. Check against two-level Boltzmann limit.

**Mo-3 (MODERATE). TRK sum-rule inconsistency.** Part 3 (§3.3.2) states Σf = N_e; Part 5 (§5.7) and the equation catalog (Table 5.1, row 5.7) state Σ_i f_{ij} = 1 "one classical oscillator per electron" — correct only for one-electron atoms; for N-electron atoms the sum over final states from any initial level is N_e. Reconcile the two statements.

**Mo-4 (MODERATE). Inst-06 §7.5.2 — opacity stimulated-emission term has an extra degeneracy factor.** Printed κ_ν = Σ_l n_l[σ_lu − (g_l/g_u)σ_ul·(n_u/n_l)] = n_lσ_lu − n_u σ_ul (g_l/g_u). Standard form: κ_ν = Σ_l n_l σ_lu [1 − (n_u g_l)/(n_l g_u)] = n_lσ_lu − n_u σ_ul (with σ_ul = (g_l/g_u)σ_lu). The printed expression under-weights stimulated emission by a factor g_l/g_u unless σ_ul is redefined — state the convention or fix the formula.

**Mo-5 (MODERATE). Inst-08 Worked Example 10.1 — muonic-H reduced mass miscomputed.** μ_red printed as 185.75 m_e; correct μ = (206.768×1836.152)/(206.768+1836.152) = **185.86 m_e**. Downstream results (a = 285 fm, E₁ = −2.53 keV, finite-size ratio ≈6.4×10⁶) remain correct at quoted precision, but the intermediate number should be corrected.

**Mo-6 (MODERATE). Inst-09 §12.1 / Worked Example 12.1 — hyperfine labels garbled; CREMA constant to verify.** "ν(2S F=1/2 → 2P F=2 3/2)" — muonic hydrogen's hyperfine states are F = 0,1 (muon + proton both spin-½); F = 1/2 does not exist. "F = 0/1/2" is garbled. Also verify the decomposition constant ΔE_Lamb = 206.0668(25) meV against Antognini et al., *Science* 339 (2013) 417 (commonly quoted ~206.03 meV); the transition frequencies 49,881.88 and 54,611.16 GHz are the correct CREMA values.

**Mo-7 (MODERATE). Inst-10 §15.4 / plan/BIBLIOGRAPHY.md B07 — Balmer 1885 venue is likely wrong.** B07 cites *Wiener Berichte* 49 (1885) 764–766. Verified by audit: Balmer's note was presented to the **Naturforschende Gesellschaft, Basel** (*Verhandl. d. Naturforsch. Ges. zu Basel* 7, 1885, p. 548 ff.) and reprinted in **Annalen der Physik 261 (1885) 80–82, DOI 10.1002/andp.18852610506**. The Wiener Berichte citation needs confirmation or correction (it may be a secondary reprint); recommend a B64 entry or erratum to B07. The fitted constant b = 3645.6 Å quoted in Inst-01/02 matches the original text — that part is correct.

**Mi-1 (MINOR). Inst-05 §6.3.2** attributes g = 2.0023193 to Kusch's 1947–48 measurements; that is the modern value — Kusch measured ~2.00229(8). Historical precision nit.

**Mi-2 (MINOR). Inst-07 §9.5.2** quotes PRad r_p = 0.831(7) fm; the published total uncertainty is ~0.014 fm (0.831(7) appears to be statistics only). Verify against PRad 2019.

**Mi-3 (MINOR). Inst-03 §4.4.1** uses m_e = 9.1093837015×10⁻³¹ kg and μ_B = 9.2740100783×10⁻²⁴ J/T — these are CODATA **2018** values; CODATA 2022 gives 9.1093837139×10⁻³¹ kg and 9.2740100657×10⁻²⁴ J/T. Differences are ~10⁻⁹ relative — update or annotate.

**Mi-4 (MINOR). Inst-05 §6.4.7** quotes "He 1s² Lamb shift of order 1.8 GHz" — plausible but unverified in the installment; flag for source check.

**Mi-5 (MINOR). Inst-10 §10.2.1-era text** cites "subsequent 2016 Science report" for CREMA — verify (the 2016 *Science* 353:669 paper is muonic **deuterium**, not hydrogen; hydrogen follow-ups are 2010 *Nature* and 2013 *Science*).

### A.3 Items checked and found acceptable

- Dirac formula (Part 5 §5.4, Part 6 §6.3.1), Zα-expansion, g_J values (g = 2 for ²S1/2, 4/3 for ²P3/2) ✓; Landé formula and Paschen–Back limit ✓; Keldysh parameter definition ✓; Landau–Zener formula ✓; Levinson δ_l(0) = n_lπ ✓; partial-wave σ_l = (4π/k²)(2l+1)sin²δ_l ✓; effective-range expansion ✓; Saha and Boltzmann forms ✓; Einstein relations ✓; Wigner–Eckart/3j/6j conventions (Edmonds) ✓; WKB/Bohr–Sommerfeld with Maslov ½ and Langer correction ✓; quantum-defect E = −R/(n−μ_l)² ✓ (both δ_l/π and μ_l conventions stated); Fano profile σ_bg(q+ε)²/(1+ε²) ✓; Thomas–Fermi Z^{−1/3}/Z^{7/3} scaling and ~0.77 prefactor (flagged Level C in text — acceptable); p² Cowan-normalization term energies (ordering correct; convention caveat stated); helium variational numbers ✓ (except M-4's first-order row); muonic-H scaling, Ar strong-field parameters, CREMA extraction arithmetic ✓ (except Mo-5/Mo-6).
- No CRITICAL errors found: no misrepresented laws, no invalid derivations, no fabricated keys, no dimensional breakdowns that survive the unit checks.

---

## B. Mathematical integrity report

All displayed master equations in Part 5 (Table 5.1) are dimensionally consistent in SI with conventions flagged. Issues:

| # | Location | Problem | Severity |
|---|----------|---------|----------|
| B-1 | Inst-02 Ex. C; Inst-04 Ex. A | ṽ arithmetic (see M-1, M-2) | MAJOR |
| B-2 | Inst-03 §4.4.1; Inst-02 Ex. B | unit/exponent labels on hc and E_h/hc (10⁻¹⁶ J·cm; 10⁷ cm⁻¹) | MODERATE |
| B-3 | Inst-04 §5.11 | detailed-balance degeneracy ratio inverted | MODERATE |
| B-4 | Inst-04 §5.7 / Inst-02 §3.3.2 | TRK sum rule stated as 1 vs N_e inconsistently | MODERATE |
| B-5 | Inst-06 §7.5.2 | opacity stimulated-emission factor | MODERATE |
| B-6 | Inst-05 §6.3.2 | α⁴mc²/64 should be /32 | MODERATE |
| B-7 | Inst-05 §6.4.6 table | first-order PT −3.375 should be −2.75 a.u. | MAJOR |
| B-8 | Inst-08 Ex. 10.1 | μ_red = 185.75 should be 185.86 m_e | MODERATE |

No invalid derivations, no missing factors of 2π/ħ in displayed relations that propagate to wrong conclusions, no sign-convention errors that affect physics (the f_ij negative-emission convention is stated correctly).

---

## C. Coverage and completeness report

All 15 parts are present and internally consistent with `00_metadata.json` `sections_completed`. TOC coverage: every §-range in `TOC_AND_ALLOCATION.md` is claimed and spot-verified present.

**Density/shortfall assessment.** Parts 1–4 ran systematically under TOC estimates (Inst-01: 6,951 vs ~9,000; Inst-02: 7,125 vs ~10,500; Inst-03: 6,972 vs ~8,500; Inst-04: 6,915 vs ~8,500 — cumulative deficit ~9,600 words), while Inst-07–10 overran by ~+8,700. Net: 74,921 words (−79, −0.1%). **Assessment:** the shortfall is absorbed and the treatise meets its target within noise; **no expansion errata is required for the word target.** However, Parts 1–4 (history, concepts, mathematical foundations, laws) are visibly thinner than planned — Part 3 (concepts/terminology, planned 8,500) received roughly half that inside Inst-02, and Part 4's mathematical treatment is competent but survey-level. Given the domain's importance as the "first applied-QM domain," an *optional* expansion errata on §3.4 (field-interaction concepts) and §4.2 (angular-momentum worked examples beyond the spin-½ case) is recommended but not blocking. Classification: MODERATE (coverage adequate, depth uneven).

**Topic coverage vs TOC:** all planned topics present. Thin spots worth noting (not errors): dielectronic recombination and satellite-line physics only appear in passing (§9.3.2); metastable-state kinetics covered but brief; multi-photon/strong-field physics deliberately bounded to SFA/ATI level with D15/D44 cross-refs (appropriate); nuclear-polarization and recoil covered at Level B. No entire TOC subtopic is missing.

---

## D. Source verification report

- **Citation-key integrity:** every `[D18-Bnn]` key used in installments falls within B01–B63 defined in `plan/BIBLIOGRAPHY.md`. No out-of-range keys, no fabricated entries detected. B56–B63 were verified against DOI/publisher records at insertion (`audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` documents the checks — plausible and internally consistent).
- **DOI/ISBN spot-check:** B10 (Millikan DOI 10.1103/PhysRev.2.109), B11 (Rutherford DOI 10.1080/14786440508637080), B17 (Stern–Gerlach DOI 10.1007/BF01326983), B21 (Lamb–Retherford DOI 10.1103/PhysRev.72.241), B22 (Kusch DOI 10.1103/PhysRev.73.1023), B26 (Maiman DOI 10.1038/187493a0), B56–B62 DOIs — all consistent with known records. ISBNs not independently re-verified (flagged by authors; reasonable given they are standard editions).
- **B07 (Balmer 1885):** venue likely incorrect — see Mo-7. The *Wiener Berichte* citation is not confirmed; the Basel *Verhandl.* and *Ann. Phys.* 261:80–82 (DOI 10.1002/andp.18852610506) venues are verified.
- **Five documented gaps (Inst-10 §15.4):** (1) Maslov-index canonical source — recommend **B64** (e.g., Maslov, *Théorie des perturbations et méthodes asymptotiques*, or Langer 1937 already at B60 — partial coverage exists; a dedicated Maslov/Fedoriuk source would close it). (2) Hund's rules — recommend **B65** (Hund 1925/1927 originals or Slater 1929 *Phys. Rev.* 35, 210). (3) Balmer venue — correct B07 or add **B64** as above. (4) CREMA/PSI papers — recommend **B66–B68**: Pohl et al., *Nature* 466 (2010) 213–216; Antognini et al., *Science* 339 (2013) 417–420; Pohl et al., *Science* 353 (2016) 669–673 (muonic deuterium). (5) Collaboration papers (ALPHA, ASACUSA, BASE, PRad, FNAL Muon g−2) — recommend **B69+** for primary papers or an explicit documented waiver (collaboration-name citation is defensible if the primary papers are named in Part 15).
- **Verdict:** bibliography is substantially sound; no fabricated references found. Gaps are honestly documented; recommend B64–B70 additions or waivers before final sign-off.

---

## E. Missing topics and sections

No TOC-mandated topic is absent. Candidate errata-level additions (all MODERATE/MINOR, none blocking):

1. **Dielectronic recombination / satellite lines** — mentioned only in passing (§9.3.2); a short subsection in Part 7 §7.1.3 would close the autoionization↔recombination loop. MODERATE (optional).
2. **Radiative lifetime / metastable-state kinetics** — scattered across §§7.3, 7.4.3, 9.x; a consolidated treatment is thin. MINOR–MODERATE.
3. **Two-photon/ resonance ionization spectroscopy details** — treated at concept level; acceptable given D44 boundary. MINOR.
4. **Expansion of §3.4/§4.2** — see Section C (Part-2/early-part density). MODERATE (optional).

No missing *fundamental* topics: quantization, exclusion, spin, QED corrections, hyperfine, isotope shifts, collisions, Rydberg, plasma atoms, precision frontier, and applications are all treated at appropriate depth for a 75k treatise.

---

## F. Recommended corrections (ERRATA list)

Corrections must be applied as a dated errata note/errata installment per STANDARDS_ADDENDUM S4 — not silent edits. Recommended `audit/PHYS-D18_ERRATA.md` (or Inst-11 errata installment) containing:

| ID | File/section | Correction |
|----|--------------|------------|
| E-1 | Inst-02 §2.B.1 Ex. C | ṽ = 15,233.0 cm⁻¹; λ_vac = 656.49 nm; residual vs NIST ≈ 0.03 nm (fine structure + Lamb shift); fix hc = 1.98644586×10⁻²³ J·cm (or 10⁻¹⁶ J·nm) |
| E-2 | Inst-04 §5.2 Ex. A | ṽ = 15,232.997 cm⁻¹; λ_vac = 656.49 nm; clarify that 656.46 nm is the observed NIST value (fine-structure shifted), not the formula output; fix "2.1947×10⁷ cm⁻¹" → m⁻¹ label |
| E-3 | Inst-02 Ex. B; Inst-06 §7.2.1 | Na D2 vacuum = 589.158 nm (air 588.995), D1 vacuum = 589.756 nm (air 589.592); recompute ν = 508.85 THz, ṽ = 16,973.4 cm⁻¹, E = 2.1045 eV; correct the "0.09%" claim to ~0.028% |
| E-4 | Inst-05 §6.4.6 table | first-order PT row: −2.75 a.u. = −74.83 eV (not −3.375/−91.85) |
| E-5 | Inst-05 §6.3.2 | α⁴mc²/64 → α⁴mc²/32 |
| E-6 | Inst-04 §5.11 | detailed-balance: (g_k g_l/g_i g_j) e^{−ΔE/kT} |
| E-7 | Inst-04 §5.7 / Table 5.1 | TRK sum rule: Σf = N_e (state the one-electron case = 1 explicitly) |
| E-8 | Inst-06 §7.5.2 | opacity formula: κ_ν = Σ_l n_l σ_lu [1 − (n_u g_l)/(n_l g_u)] |
| E-9 | Inst-08 Ex. 10.1 | μ_red = 185.86 m_e (recompute a, E₁ — unchanged at quoted precision) |
| E-10 | Inst-09 §12.1/Ex. 12.1 | hyperfine labels F = 0,1 (not F = 1/2); verify 206.0668(25) meV constant |
| E-11 | plan/BIBLIOGRAPHY.md B07 | Balmer venue → Basel Verhandl. 7 (1885) p. 548ff. and/or Ann. Phys. 261:80–82, DOI 10.1002/andp.18852610506; or add B64 |
| E-12 | bibliography | add B64–B70 (Maslov, Hund, CREMA Pohl 2010/Antognini 2013/Pohl 2016, PRad, ALPHA/ASACUSA/BASE primary keys) or document waivers |
| E-13 | Inst-05 §6.3.2 / Inst-07 §9.5.2 / Inst-03 §4.4.1 | Kusch g value attribution; PRad uncertainty; CODATA 2022 constant values (m_e, μ_B) |
| E-14 | Inst-10 §10.2.1 | "2016 Science report" → muonic deuterium (Science 353:669); hydrogen refs are 2010 Nature / 2013 Science |

---

## G. Final readiness assessment

**Verdict: AUDITED WITH FLAGS — not ready for `complete_audited` until errata applied.**

- **No CRITICAL issues.** The theoretical framework, master equations, model hierarchy, and all major physical claims are correct.
- **4 MAJOR issues**, all localized to worked-example arithmetic/data (Hα wavenumber computed twice inconsistently and wrongly; Na D-line wavelengths wrong/convention-mixed; helium first-order benchmark wrong). These are exactly the kind of errors a precision treatise cannot leave standing — they propagate into the "unit check" pedagogy the treatise advertises.
- **~8 MODERATE issues**: inverted detailed-balance degeneracies, TRK sum-rule inconsistency, opacity stimulated-emission factor, Dirac-splitting coefficient, muonic reduced mass, hyperfine-label garbling, Balmer venue.
- **Bibliography:** sound overall; B07 needs correction; five gaps need B64+ keys or documented waivers.
- **Coverage:** complete per TOC; early-part density shortfall absorbed within target (74,921 vs 75,000, −0.1%) — waived with justification; optional Part-3/4 expansion errata recommended.

**Required before `complete_audited`:** apply ERRATA E-1–E-14 (dated correction note per S4 — do not silently edit audited prose); add/waive B64+ bibliography keys; update `00_metadata.json` `status` → `audited_with_flags` now, and → `complete_audited` after errata are applied and re-verified.

**Metadata status set by this audit:** `audited_with_flags`.
