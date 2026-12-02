---
title: "PHYS-D18 — ERRATA INSTALLMENT 02 (Re-Audit Residual Corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-30
installment: "ERRATA-02 · **Date applied:** 2026-11-24 · **Basis:** `audit/PHYS-D18_REAUDIT.md` §5 residuals R-1–R-4 · **Standard:** STANDARDS_ADDENDUM S4 — corrections recorded here as dated notes; **no installment prose was silently rewritten**. This installment dispositions the four documentation/labeling residuals found during re-audit of ERRATA-01; all physics corrections from ERRATA-01 (E-1–E-14 + Mi-4) were verified correct by the re-audit and are unaffected."
---
# PHYS-D18 — ERRATA INSTALLMENT 02 (Re-Audit Residual Corrections)

**Installment:** ERRATA-02 · **Date applied:** 2026-11-24 · **Basis:** `audit/PHYS-D18_REAUDIT.md` §5 residuals R-1–R-4 · **Standard:** STANDARDS_ADDENDUM S4 — corrections recorded here as dated notes; **no installment prose was silently rewritten**. This installment dispositions the four documentation/labeling residuals found during re-audit of ERRATA-01; all physics corrections from ERRATA-01 (E-1–E-14 + Mi-4) were verified correct by the re-audit and are unaffected.

Each entry gives: **residual** → **correction** → **verification**.

---

## RE-1 — ERRATA-01 E-1 location note (residual R-1, MINOR)

- **ERRATA-01 E-1 states:** the Hα Rydberg worked example "actually lives in Inst-01 §2.B.1," correcting the audit's "Inst-02 §2.B.1."
- **Correction:** **the re-audit (and the original audit) is right — the example is in Inst-02 §2.B.1** (`installments/PHYS-D18-Inst-02.md`, "Worked Example C," lines ~63–68, printing ṽ = 15,241.05 cm⁻¹, λ_vac = 656.12 nm, hc = 1.98644586×10⁻¹⁶ J·cm). Inst-01 covers only Part 1 + §2.A.1–2.A.4 and contains no Hα worked example. ERRATA-01's parenthetical relocation was itself an error.
- **Scope:** the corrected values in E-1 (ṽ = 15,233.0 cm⁻¹, λ_vac = 656.49 nm, residual ~0.03 nm, hc unit label) are **unaffected** — only the file pointer was wrong. Read E-1's location as **Inst-02 §2.B.1**.


![PHYS-D18 Atomic Physics: Bohr levels E_n=−13.6/n² eV & series wavelengths](assets/plots/bohr_levels.png) <!-- asset:PHYS-D18-bohr_levels.png -->
## RE-2 — Inst-10 Table 13.8 air/vacuum labeling (residual R-2, MINOR–MODERATE)

- **Printed:** `installments/PHYS-D18-Inst-10.md` Table 13.8 is headed "Alkali D lines (**vacuum** wavelengths)" (line ~323), but the **Na row (5895.92/5890.00 Å = 589.592/589.000 nm) and K row (7698.96/7664.90 Å = 769.896/766.490 nm) are AIR values** — verified against NIST ASD / Steck (K I air 7698.9645/7664.8991 Å; Steck K D1 air 769.8965/vac 770.1084 nm, D2 air 766.4899/vac 766.7009 nm). The **Rb and Cs rows ARE vacuum** (794.979/780.241 nm; 894.593/852.347 nm) and are correct.
- **Correction (authoritative):** either relabel the Na/K rows as air wavelengths, or replace with vacuum values — Na D1/D2 vacuum = **5897.56/5891.58 Å**; K D1/D2 vacuum = **7701.08/7667.01 Å**. Ground-state hyperfine splittings in the same table are unaffected. ERRATA-01 E-3's "acceptable if labeled" disposition is superseded: the values are *mislabeled*, not unlabeled.

## RE-3 — ERRATA-01 E-13 / audit Mi-2 location (residual R-3, MINOR)

- **ERRATA-01 E-13 (from audit Mi-2) locates** the PRad "r_p = 0.831(7) fm" quote at "Inst-07 §9.5.2."
- **Correction:** the quote is at **Inst-09 §12.1** (`installments/PHYS-D18-Inst-09.md`, "Status" paragraph, line ~191): "PRad electron–proton scattering experiment (2019) measured r_p = 0.831(7) fm." Inst-07 §9.5.2 (lines ~318–320) discusses the puzzle but quotes only ~0.84087 vs ~0.875 fm — no 0.831 figure. The correction itself (total u ≈ √(7²+12²) ≈ 0.014 fm, matching [D18-B69]) is **correct**; only the file/section pointer was wrong.

## RE-4 — Inst-09 Worked Example 12.1 Step 3 reduced mass (residual R-4, MINOR)

- **Printed:** Inst-09 Ex. 12.1 Step 3 (line ~255) carries μ_red = **185.75 m_e** and finite-size ratio **6.42×10⁶**.
- **Correction:** same fix as ERRATA-01 E-9 applies — μ_red(μH) = 206.768×1836.152/2042.920 = **185.86 m_e**, giving ratio (185.86/0.99946)³ ≈ **6.43×10⁶**. Immaterial at quoted precision (downstream 139 kHz figure unchanged); recorded for consistency with E-9.

---

## Status

All re-audit residuals R-1–R-4 are now dispositioned: two pointer corrections (RE-1, RE-3), one labeling fix (RE-2, authoritative corrected values supplied), one consistency note (RE-4). Combined with the re-audit verdict (all E-1–E-14 + Mi-4 verified correct; E-10 CREMA constant adjudicated acceptable as theory+TPE 206.0668(25) = 206.0336(15) + 0.0332(20) meV), the treatise is promoted to **`complete_audited`**.
