---
title: "PHYS-D44 — BIBLIOGRAPHY GAP RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** gaps documented in Installment 1–5 SESSION CONTINUITY RECORDs and `00_metadata.json` `known_limitations` · **Action:** verified real publication details via web search; appended new entries to `plan/BIBLIOGRAPHY.md` as keys **96–99**. No installment or metadata files were modified."
---
# PHYS-D44 — BIBLIOGRAPHY GAP RESOLUTION AUDIT

**Date:** 2026-11-24 · **Scope:** gaps documented in Installment 1–5 SESSION CONTINUITY RECORDs and `00_metadata.json` `known_limitations` · **Action:** verified real publication details via web search; appended new entries to `plan/BIBLIOGRAPHY.md` as keys **96–99**. No installment or metadata files were modified.

## Gaps addressed

| # | Gap (source of flag) | Status | Added key | Verified details |
|---|---|---|---|---|
| 1 | `I_sat ≈ 3.6 mW/cm²` for ⁸⁷Rb D₂ marked Level B (Inst-03 §4.x worked example; Inst-04 Inst-05 §5.1; Inst-01 continuity "verify against [D44-B54] table") | **RESOLVED — with a convention caveat** | **B96** | Steck, *Rubidium 87 D Line Data*, rev. 2.3.4 (8 Aug 2025), steck.us/alkalidata. Table 7: I_sat = **1.669(2) mW/cm²** for the strict cycling transition (F=2, m_F=±2 → F'=3, m_F'=±3, σ±); **3.577(4) mW/cm²** isotropic F=2→F'=3; **2.503(3) mW/cm²** far-detuned π. The text's "≈3.6 mW/cm²" matches the **isotropic** convention — it is NOT the cycling-transition value (1.669 mW/cm²). Flag can be raised to Level A for the isotropic number; the "cycling transition" label in the worked examples is a misnomer and should be corrected at the next installment pass. |
| 2 | 2024–2025 Nobel Physics prizes not tabulated; §2.13 timeline note (Inst-02, Inst-03, Inst-04, Inst-05) | **RESOLVED** | **B99** | NobelPrize.org press releases, 8 Oct 2024 / 7 Oct 2025. 2024: J. J. Hopfield & G. Hinton, "for foundational discoveries and inventions that enable machine learning with artificial neural networks" (out of AMO scope; note only). 2025: J. Clarke, M. H. Devoret, J. M. Martinis, "for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit" (Josephson-junction circuit quantum mechanics — quantum-technology relevant; worth a timeline-table row with an out-of-AMO-scope annotation). |
| 3 | Delayed-self-heterodyne linewidth method Level B (§4.12, Inst-04 §4.12; Inst-05 known_limitations "remains Level B") | **RESOLVED (source anchor added)** | **B98** | Okoshi, Kikuchi & Nakayama, "Novel method for high resolution measurement of laser output spectrum," *Electron. Lett.* **16** (1980), 630–631, DOI 10.1049/el:19800437 — the original delayed self-heterodyne linewidth method. |
| 4 | §4.3 Doppler damping coefficient α schematic → §5.3 rigorous derivation (Inst-03, Inst-04 flags; §5.3 marked RESOLVED inline) | **RESOLVED (theory anchor added)** | **B97** | Gordon & Ashkin, "Motion of atoms in a radiation trap," *Phys. Rev. A* **21** (1980), 1606–1609, DOI 10.1103/PhysRevA.21.1606 — primary quantum-theory source for the radiation-pressure force's first-order velocity dependence and momentum-diffusion fluctuations underlying §5.3's α and T_D derivation. §5.3's convention note (I_sat convention factor of two) is consistent with Steck's published I_sat values (B96). |

## Skipped / unverified items

- **Mercer, J. Lightwave Technol. (1991), DOI 10.1109/50.76663** — "1/f frequency noise effects on self-heterodyne linewidth measurements": DOI verified via search snippet but volume/pages not confirmed; **not added** to avoid a partially-fabricated entry. The 1/f caveat in §4.12 can cite B98 alone or add Mercer after a full citation check.
- **Okoshi, Kikuchi & Nakayama, IEEE J. Quantum Electron. QE-16, 581–587 (1980)** ("Novel method of characterizing a laser diode having arbitrary output beam"): widely cited companion paper; page/volume numbers not fully re-verified in this pass — **not added**; B98 (Electron. Lett. companion) already anchors the method.
- No other named-but-uncited works found in the continuity records beyond the four items above. The remaining Level-B flags in the continuity records (e.g., Schawlow–Townes prefactor convention, quantum-illumination advantage claims, anomalous ion heating, modern photon-mass/short-range-gravity/α̇ bounds) are physics-content flags scheduled for the Part-15 refresh, not missing bibliography entries — they remain open by design and were intentionally not closed here.

## Remaining gaps

1. §2.13 Nobel timeline table still lacks a 2024/2025 row — text update needed in a future installment (B99 now provides the verified data).
2. Worked examples calling I_sat ≈ 3.6 mW/cm² the "cycling transition" value should be relabeled "isotropic" (or switched to 1.669 mW/cm²) at the next pass — flagged for the editor, not edited per task scope.
3. B91 (Nobel archive, 1922–2023) is superseded in coverage by B99 for 2024–2025; consider merging at Part 15 formal bibliography stage.
