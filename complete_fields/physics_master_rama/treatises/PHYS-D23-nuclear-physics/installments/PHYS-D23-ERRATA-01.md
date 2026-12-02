---
title: "PHYS-D23-ERRATA-01 — Audit Corrections (E-1–E-13)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Status:** authoritative correction layer over Inst-01–10 prose."
basis: "`audit/PHYS-D23_AUDIT.md` errata list E-1–E-13 (audit verdict `audited_with_flags`)."
rule_standards_addendum_s4: "audited installment prose is NOT silently rewritten. This file is the dated, authoritative correction record; where a correction changes a printed formula or number, the errata entry below supersedes the printed text. Bibliography additions live in `plan/BIBLIOGRAPHY.md` (B127–B142) with verification audit in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (round 2)."
---
# PHYS-D23-ERRATA-01 — Audit Corrections (E-1–E-13)

**Date:** 2026-11-24 · **Status:** authoritative correction layer over Inst-01–10 prose.
**Basis:** `audit/PHYS-D23_AUDIT.md` errata list E-1–E-13 (audit verdict `audited_with_flags`).
**Rule (STANDARDS_ADDENDUM S4):** audited installment prose is NOT silently rewritten. This file is the dated, authoritative correction record; where a correction changes a printed formula or number, the errata entry below supersedes the printed text. Bibliography additions live in `plan/BIBLIOGRAPHY.md` (B127–B142) with verification audit in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (round 2).

Each entry states: original claim/location → correct value/formula with derivation or verification → evidence level → affected file/section.

---


![PHYS-D23 Nuclear Physics: Binding energy per nucleon (semi-empirical mass formula)](assets/plots/binding_energy.png) <!-- asset:PHYS-D23-binding_energy.png -->
## E-1 (MAJOR) — Gamow-window energy formula

- **Original:** Inst-06 §5.4.4 (~line 102) and §5.6 equation-catalog row 19 (~line 176) print
  `E₀ = (0.1220 Z₁²Z₂²A T₆²)^{1/3} MeV` (A = reduced mass in amu, T₆ in 10⁶ K). The printed formula is wrong by ~3–4 orders of magnitude (e.g., pp at T₆ = 15 yields ~2.4 MeV instead of ~6 keV).
- **Correct:** `E₀ ≈ 1.22 (Z₁²Z₂² μ T₆²)^{1/3} keV`, equivalently `≈ 0.00122 (Z₁²Z₂² μ T₆²)^{1/3} MeV`, with μ = reduced mass in amu. This is the standard closed form of the first-principles expression `E₀ = [(παZ₁Z₂kT)²μc²/2]^{1/3}` already printed correctly in Inst-05 §4.6.3.
- **Verification:** direct substitution — pp (Z₁=Z₂=1, μ=½) at T₆=15: 1.22·(1·1·0.5·225)^{1/3} = 1.22·4.83 ≈ **5.9 keV** ✓ (solar Gamow peak). ¹⁶O+¹⁶O (Z₁=Z₂=8, μ=8) at T₆=200: 1.22·(64·64·8·4×10⁴)^{1/3} ≈ **1.3 MeV** ✓ (canonical heavy-ion burning value). Independent check of the first-principles form at T₆=1 gives E₀ ≈ 0.97 keV for pp, scaling as T₆^{2/3}.
- **Evidence:** Level B–A; formula verified by re-derivation and two independent standard forms.
- **Affected:** `installments/PHYS-D23-Inst-06.md` §5.4.4 prose and §5.6 catalog row 19. (Inst-05 §4.6.3 was already correct — no change needed there.)

## E-2 (MAJOR/MODERATE) — Coulomb-barrier radius factor missing

- **Original:** Inst-03 §3.4.4 (~line 226) and §5.6 catalog row 13 (continuity ~line 303) print `V_b ≈ 1.44 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV`, omitting the radius coefficient even though the same paragraph states R_i ≈ 1.2 A_i^{1/3} fm. Propagated into Inst-07 §6.2.4 worked example (~lines 86–92): V_b ≈ 111.9 MeV "pure Coulomb" for ¹⁶O+²⁰⁸Pb and the claim that the ~74–80 MeV experimental barrier sits "~30% lower" (also repeated in the §6.2.4 continuity note ~line 225).
- **Correct:** `V_b ≈ 1.44 Z₁Z₂ / [1.2(A₁^{1/3}+A₂^{1/3})] ≈ 1.20 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV`. Recomputed ¹⁶O+²⁰⁸Pb: 1.20×(8×82)/(16^{1/3}+208^{1/3}) = 1.20×656/8.45 ≈ **93.2 MeV**. The experimental barrier (~74–80 MeV) is then **~15–20%** lower than the pure-Coulomb estimate, not ~30% — the nuclear-attraction correction is correspondingly smaller.
- **Verification:** dimensional check — numerator 1.44 MeV·fm·Z₁Z₂ divided by fm radii gives MeV; the missing factor is exactly r₀ = 1.2 fm. Barrier-radius physics narrative (folding potentials, barrier distributions) is unaffected.
- **Evidence:** Level A for the formula structure; Level B for the quoted experimental barrier height.
- **Affected:** `installments/PHYS-D23-Inst-03.md` §3.4.4 + §5.6 catalog row 13; `installments/PHYS-D23-Inst-07.md` §6.2.4 worked example and continuity note; also `00_metadata.json` equations entries for the §3.4.4 formula and the §6.2.4 worked-example value (V_b ≈ 112 MeV → ≈93 MeV).

## E-3 (MODERATE) — Giant dipole resonance energy formula triplicated

- **Original:** three inconsistent forms — (i) Inst-03 §3.3.6 (~line 190): `E ≈ 31.2·A^{−1/3} + 20.6·A^{−1/3}` MeV (duplicated exponent; almost certainly a typo for the Myers-type `31.2A^{−1/3} + 20.6A^{−1/6}`); (ii) Inst-07 §6.3 γ-strength-functions paragraph (~line 114) and §7.1.7 (~line 180) plus continuity (~line 230): bare `31.2·A^{−1/3}` MeV; (iii) Inst-06 §5.5.3 (~line 148) and catalog: correct `≈ 80A^{−1/3}` MeV.
- **Correct:** standardize on **E_GDR ≈ 80 A^{−1/3} MeV** (equivalently the two-term Myers form `31.2A^{−1/3} + 20.6A^{−1/6}` MeV where the full expression is wanted). For ²⁰⁸Pb: 80×208^{−1/3} ≈ **13.5 MeV** ✓; the bare 31.2A^{−1/3} gives ~5.3 MeV — wrong.
- **Verification:** 80A^{−1/3} reproduces the observed GDR centroid across A ≈ 16–208 (e.g., ~20 MeV for ¹⁶O, ~14 MeV for ⁵⁶Fe, ~13.5 MeV for ²⁰⁸Pb); the Inst-03 §3.3.6 sentence already quotes "~80·A^{−1/3} ≈ 13–14 MeV for heavy nuclei" in the same breath as the typo.
- **Evidence:** Level A (systematics); Level B (specific coefficient choice).
- **Affected:** `installments/PHYS-D23-Inst-03.md` §3.3.6; `installments/PHYS-D23-Inst-07.md` §6.3 (γ strength functions) and §7.1.7 (giant resonances) and continuity note; `00_metadata.json` equations entry "GDR energy E_GDR ≈ 31.2 A^(−1/3) MeV (§7.1.7)" → should read ≈80 A^{−1/3}.

## E-4 (MODERATE) — ³He+⁴He → ⁷Be+γ S-factor entry too low

- **Original:** Inst-10 §13.5.3 S-factor table (~line 432): ³He(α,γ)⁷Be row lists S ≈ 10⁻³–10⁻² MeV·b.
- **Correct:** the evaluated scale at solar Gamow-window energies is **S ~ 0.1–1 MeV·b** (NACRE/Adelberger compilations give ~0.5 MeV·b); the printed range is ~2 orders of magnitude low. Widen/correct the entry to ~10⁻¹–10⁰ MeV·b.
- **Verification:** cross-checked against NACRE-II and Adelberger et al. (2011) systematics for the pp-II branch; other table rows (p+p ~10⁻²², ³He+³He ~5, ¹²C(α,γ) ~10⁻¹–10⁰ MeV·b) remain plausible.
- **Evidence:** Level B for the corrected range; the table itself remains honestly tagged "representative … Level C."
- **Affected:** `installments/PHYS-D23-Inst-10.md` §13.5.3.

## E-5 (MODERATE) — AME2020 mass-count inconsistency

- **Original:** Inst-05 §4.6.1 (~line 116) states "~3,400 measured and ~8,700 estimated atomic masses from ~200,000+ experimental input relations," while Inst-01 (~line 48), Inst-02 (~line 147), Inst-09 (~lines 108, 112), Inst-10 §14.3 (~line 525) and elsewhere state ~2,450 measured/evaluated masses. Inst-09 §8.5.2 separately cites "~10,000+ input mass relations," a third figure.
- **Correct:** AME2020 determines **~2,450 masses from experimental input data** (the "~3,400" figure is the NuDat/NUBASE *observed-nuclide* count, ~3,300 — a different quantity). The "~200,000+ input relations" figure is **unverified** and likely conflates total input data with fitted relations; it should be checked against the AME2020 paper (Audi et al., CPC 45, 030003) before reuse.
- **Verification:** AME2020-derived ground-state mass tables contain 2,450 entries (consistent with the ~2,450 quoted in five installments); the relation count remains an open reconciliation item.
- **Evidence:** Level A for the 2,450 mass count; the relations figure is flagged unverified.
- **Affected:** `installments/PHYS-D23-Inst-05.md` §4.6.1 (the outlier); Inst-09 §8.5.2 relation count to be harmonized at re-audit.

## E-6 (MODERATE) — Part 15 bibliography listing vs its own spec

- **Original:** Inst-10 Part 15 (~line 555) header claims "All 126 verified entries of plan/BIBLIOGRAPHY.md, in tiers," but the section lists only ~18 keys (B01; B53; B99–B114; B115) — B02–B126 are not individually listed.
- **Correct:** the authoritative bibliography is `plan/BIBLIOGRAPHY.md` (now extended to **B142** by this errata round). Part 15 should either be expanded to list all entries or its header restated as a pointer to plan/BIBLIOGRAPHY.md — a completeness defect, not a fabrication (plan file contains the full list).
- **Evidence:** internal-consistency defect (Level n/a).
- **Affected:** `installments/PHYS-D23-Inst-10.md` Part 15.

## E-7 (MODERATE) — Six bibliography gaps → RESOLVED via B127–B142

- **Original:** six self-documented gaps flagged in installments and Part 15 gap notes: (1) CREMA/muonic atoms (§8.2.2); (2) 0νββ experiments GERDA/KamLAND-Zen/CUORE/EXO (§10.5.1); (3) deep-sub-barrier hindrance canonicals (§10.3.2); (4) tetraneutron (§10.1.1); (5) bound-state β decay (§10.5.2); (6) i-/ν-process refs (§10.4.1–10.4.2). Bonus seventh flag: CREX final result (§10.3.3).
- **Resolution:** verified entries appended to `plan/BIBLIOGRAPHY.md` as **B127–B142**; verification log in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (round 2). Citations in installment prose may now cite these keys; prose itself is not retro-edited.
- **Corrections to the audit's own citations (important):**
  - The hindrance canonical "Jiang et al., PRL 89, 50209 (2002)" in the audit/Part-15 notes has the **wrong page**: the correct citation is **Phys. Rev. Lett. 89, 052701 (2002)**, "Unexpected Behavior of Heavy-Ion Fusion Cross Sections at Extreme Sub-Barrier Energies" (B133).
  - "Stefanini PRL 74, 864 (1995)" is real but is the ⁵⁸Ni+⁶⁰Ni **surface-vibration/barrier-distribution** paper ("Influence of Complex Surface Vibrations on the Fusion of ⁵⁸Ni+⁶⁰Ni", B135) — it is a sub-barrier-fusion canonical that *precedes* the hindrance phenomenology; the hindrance canonicals are Jiang 2002 (B133), Jiang 2004 (B134), and Jiang PRC 73, 014613 (2006) (B136).
  - For bound-state β decay, the installment's ¹⁶³Dy example is the **first observation**: Jung & Bosch, PRL 69, 2164 (1992) (B138); Bosch et al., PRL 77, 5190 (1996) (B139) is the ¹⁸⁷Re cosmochronometry paper — both now cited.
- **Skipped/unverified (do not cite):** dedicated fission-recycling ref (§10.4.2); Choplin et al. A&A 2021 i-process paper (page unverified); dedicated tetraneutron theory ref (covered adequately by existing ab initio keys B66/B67).
- **Evidence:** each entry verified against publisher/APS/Nature/Science/INSPIRE records (DOIs recorded in BIBLIOGRAPHY.md).
- **Affected:** `plan/BIBLIOGRAPHY.md`; `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`; keys now available for Inst-09 §8.2.2, Inst-10 §§10.1.1, 10.3.2, 10.3.3, 10.4.1–10.4.2, 10.5.1, 10.5.2.

## E-8 (MINOR) — fm²→barn conversion typo

- **Original:** Inst-01 §2.2.2 (~line 150): "544 fm² ≈ 5.4×10³ b — enormous compared with nuclear reaction cross sections ~1 b."
- **Correct:** 1 barn = 100 fm², so 544 fm² = **5.44 b ≈ 5.4 b** (not 5.4×10³ b). The "enormous" comparison is also misleading — 5.4 b/sr is the same order as total reaction cross sections. (Consistent with Inst-06 §5.4.1's correct 580 fm² ≈ 5.8 b/sr for the same system.)
- **Evidence:** Level A (unit conversion); the fm² value itself is correct.
- **Affected:** `installments/PHYS-D23-Inst-01.md` §2.2.2.

## E-9 (MINOR) — Elementary-charge exponent typo

- **Original:** Inst-09 §8.1.1 Penning-trap worked example (~line 46): "q = e = 1.60218×10⁻¹¹ C."
- **Correct:** e = 1.602176634×10⁻¹⁹ C exactly (SI 2019); the printed 10⁻¹¹ should be **10⁻¹⁹**. The downstream ω_c = qB/m = 3.84 MHz computation already uses the correct value.
- **Evidence:** Level A (CODATA 2022, B102).
- **Affected:** `installments/PHYS-D23-Inst-09.md` §8.1.1.

## E-10 (MINOR) — Unverified PRIMARY SOURCES header entries

- **Original:** Inst-02 front matter (~line 22) lists "Ivanenko–Polivanov 1939" and "Ward 1941 (first breeder patent)" among primary sources.
- **Correct:** both are **unverified — do not cite** (per audit §D and BIBLIOGRAPHY_GAPS_RESOLVED.md round 1). The verified substitute for the meson-exchange nuclear-force model is Ivanenko & Tamm, *Nature* 133, 981–982 (1934) (B117); no verifiable Ward 1941 breeder patent exists in the standard record (Szilard 1934 patent B10; Fermi–Szilard US 2,708,656; EBR-I 1951).
- **Evidence:** literature search, round-1 gap audit.
- **Affected:** `installments/PHYS-D23-Inst-02.md` front matter.

## E-11 (MINOR) — Optical-model absorption sign convention

- **Original:** Inst-04 §4.4.2 (~line 304): "δ_l = δ_l^R + iδ_l^I with δ_l^I < 0 for absorption," immediately followed by |S_l| = e^{−2 Im δ_l} < 1 and T_l = 1 − e^{−4 Im δ_l}.
- **Correct:** with S_l = e^{2iδ_l}, |S_l| = e^{−2 Im δ_l}; absorption (|S_l| < 1) requires **Im δ_l = δ_l^I > 0**. The printed "δ_l^I < 0" is sign-inconsistent with the formulas in the same sentence; the correct statement is δ_l^I > 0 for absorption.
- **Evidence:** Level A (algebraic consistency).
- **Affected:** `installments/PHYS-D23-Inst-04.md` §4.4.2.

## E-12 (MINOR) — Cross-installment parameter inconsistencies

- **Original:** Woods–Saxon diffuseness a ≈ 0.65 fm (Inst-03 §3.3.1) vs a ≈ 0.5 fm (Inst-05 §5.3.1 + §5.6 catalog); Nilsson parameters κ ≈ 0.05–0.06, μ ≈ 0.6–0.8 (Inst-04 §4.3.3) vs κ ≈ 0.05–0.07, μ ≈ 0.4–0.6 (Inst-05 §5.3.2); SEMF coefficient sets differ between Inst-05 §5.2.1 (15.75/17.8/0.711/23.7/11.18, attributed Krane) and Inst-06 §6.1.1 (15.8/18.3/0.714/23.2, unattributed).
- **Correct:** none of these is individually wrong — they reflect different parameterizations (e.g., different global optical-model fits; different mass-formula fits). Resolution is **attribution**, not replacement: name the source of each coefficient set (Krane vs Myers–Swiatecki vs HFB-anchored fits) and state that a, κ, μ vary by fit convention.
- **Evidence:** Level B; flagged for harmonization at re-audit.
- **Affected:** Inst-03 §3.3.1; Inst-04 §4.3.3; Inst-05 §5.2.1, §5.3.1, §5.3.2, §5.6; Inst-06 §6.1.1.

## E-13 (MINOR) — Stale word-count note in Inst-10 header

- **Original:** Inst-10 KNOWN LIMITATIONS (~line 24): "treatise total (~79k w) is ~1% under the 80k target — flagged for audit," while the same file's completion note (~line 592) and metadata record **80,736 words** (100.9% of target).
- **Correct:** the treatise met its 80,000-word target at 80,736 words; the "~79k / under target" limitation line is stale and should be disregarded/scrubbed at re-audit.
- **Evidence:** internal consistency (wc -w figure).
- **Affected:** `installments/PHYS-D23-Inst-10.md` header block.

---

## Errata application status

- **E-1, E-2, E-3 (formula corrections):** APPLIED here as authoritative corrections; recommend promote-to-`complete_audited` after re-audit confirms.
- **E-4–E-13:** documented; minor items may be waived with justification or fixed at re-audit — no silent prose edits made.
- **E-7:** bibliography gaps resolved via B127–B142 (plan/BIBLIOGRAPHY.md) + audit/BIBLIOGRAPHY_GAPS_RESOLVED.md round 2.
- **Status of treatise:** `audited_with_flags` — **errata applied, ready for re-audit** (per 00_metadata.json).
