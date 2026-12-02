---
title: "PHYS-D43 APPLIED PHYSICS — FOCUSED RE-CHECK (POST-ERRATA-02)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/audit/PHYS-D43_REAUDIT2.md
document_type: meta
last_reviewed: 2026-11-25
re_check_date: "2026-11-25 · **Auditor role:** independent reviewer (did not write installments, ERRATA-01, or ERRATA-02)"
scope: "only the corrected entries per `audit/PHYS-D43_REAUDIT.md` §E — ERR-16 through ERR-21 in `installments/PHYS-D43-ERRATA-02.md`, the `plan/BIBLIOGRAPHY.md` B169/B175/B180/B185/B187 corrections, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` rows, and `00_metadata.json` equation/open_problems patches."
method: "independent recomputation (Python) of the rainflow count, Diesel/Otto efficiencies, and Hamrock–Dowson film thicknesses; Crossref API verification of every corrected DOI; catalog checks for the standards entries; full read of `00_metadata.json`."
---
# PHYS-D43 APPLIED PHYSICS — FOCUSED RE-CHECK (POST-ERRATA-02)

**Re-check date:** 2026-11-25 · **Auditor role:** independent reviewer (did not write installments, ERRATA-01, or ERRATA-02)
**Scope:** only the corrected entries per `audit/PHYS-D43_REAUDIT.md` §E — ERR-16 through ERR-21 in `installments/PHYS-D43-ERRATA-02.md`, the `plan/BIBLIOGRAPHY.md` B169/B175/B180/B185/B187 corrections, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` rows, and `00_metadata.json` equation/open_problems patches.
**Method:** independent recomputation (Python) of the rainflow count, Diesel/Otto efficiencies, and Hamrock–Dowson film thicknesses; Crossref API verification of every corrected DOI; catalog checks for the standards entries; full read of `00_metadata.json`.

---

## Verdict

**PASS — promote to `complete_audited`.** Every re-audit residual is resolved. One trivial title-word nit was found and fixed at the authoritative source (see R1 below); it does not affect any DOI, venue, pagination, or physics.

---

## Item-by-item results

| Item | Claim checked | Independent result | Verdict |
|---|---|---|---|
| ERR-16 rainflow | [100,−60,120,−40,80] MPa → 4 half-cycles (160/180/160/120 MPa, means 20/30/40/20), 0 closed | Re-derived via consecutive-range containment rule (a range closes only if ≤ both neighbors): ranges 160,180,160,120 — no interior range satisfies the closure condition → **zero closed cycles, four residue half-cycles**, means 20/30/40/20 MPa exactly as stated. Damage re-check with Basquin σ_a=800·N_f^{−0.09}: N_f = 1.3e11/3.5e10/1.3e11/3.2e12 for σ_a=80/90/80/60 MPa; half-cycle-weighted D ≈ 2.6e-11 ~ 10⁻¹⁰ — conclusion unchanged. | **PASS** |
| ERR-17 Diesel/Otto | η_D ≈ 0.632, η_Otto ≈ 0.685 for r=18, ρ=2, γ=1.4 | Recomputed: 18^{0.4}=3.1783 → 1/r^{γ−1}=0.3146; (2^{1.4}−1)/(1.4·1)=1.1707 → η_D = 1−0.3684 = **0.6316**; η_Otto = 1−18^{−0.4} = **0.6853**. Matches to 3 decimals. Physical conclusion (Diesel < Otto at same r for air-standard cycle) correct. | **PASS** |
| ERR-18 Hamrock–Dowson | h_min ≈ 0.106 µm, h_c ≈ 0.165 µm at G*=5060, U=4.35e-12, W=0.0109, R=20 mm | Recomputed: H_min = 2.65·G*^0.54·U^0.70·W^{−0.13} = 5.30e-6 → h_min = **0.106 µm**; H_c = 3.06·G*^0.56·U^0.69·W^{−0.10} = 8.26e-6 → h_c = **0.165 µm**. Metadata equation string correctly split into H_min/H_c entries. | **PASS** |
| B180 citations | Two real Sarpkaya papers | Crossref-verified: (1) Sarpkaya, "Vortex-Induced **Oscillations**: A Selective Review," J. Appl. Mech. 46(2) 1979, 241–258, DOI 10.1115/1.3424537 — real, 572 citations. (2) Sarpkaya, "A Critical Review of the Intrinsic Nature of Vortex-Induced Vibrations," J. Fluids & Structures 19(4) 2004, 389–447, DOI 10.1016/j.jfluidstructs.2004.02.005 — real, 1638 citations. | **PASS with nit R1** |
| B185 citations | Feiner & Griffin 2004 Parts I–II + 2002 FMM origin | Crossref-verified: Part I "Mistuning Identification of Bladed Disks Using a Fundamental Mistuning Model—Part I: Theory," J. Turbomachinery 126(1) 2004, 150–158, DOI 10.1115/1.1643913; Part II "…Part II: Application," 159–165, DOI 10.1115/1.1643914; origin "A Fundamental Model of Mistuning for a Single Family of Modes," J. Turbomachinery 124(4) 2002, 597–605, DOI 10.1115/1.1508384. All authors, venues, pages, DOIs exact. | **PASS** |
| B169 tightening | ISO 21940-32 replaces ISO 8821:1989; Part 12 replaces ISO 11342 | Wording in `plan/BIBLIOGRAPHY.md` B169 matches the re-audit correction exactly. | **PASS** |
| B175 tightening | Unconfirmed 1995 pin removed; JES 139 (1992) 3434–3449 retained | Verified independently: Macdonald, "The Point Defect Model for the Passive State," J. Electrochem. Soc. 139(12) 1992, 3434–3449, DOI 10.1149/1.2069096 — real, ~1586 citations. Generalized wording appropriate. | **PASS** |
| B187 tightening | ARP4754A superseded by ARP4754B (2023) | Verified: SAE ARP4754B issued 2023-12-20, explicitly supersedes ARP4754A (2010, withdrawn). Annotation "cite the edition current at point of use" is correct practice. | **PASS** |
| C1 pneumatic caveat | Work-per-volume framing, not force term | ERR-21 wording correct: p₁V₁/(γ−1)·[1−(p₂/p₁)^{(γ−1)/γ}] is work per unit swept volume (J/m³ basis); F = γpA/(γ−1)·[…] requires pressure×area normalization. Dimensional check consistent. | **PASS** |
| Metadata equations | rainflow / B10 / von Mises / H-D / 6310 | All five strings verified in `00_metadata.json`: line ~401 "four half-cycles…NO closed cycle"; line ~418 "B10~3.6e5" (β=2.3, η=9.6e5 → B10 = η(ln(1/0.9))^{1/β} = 9.6e5·0.10536^{0.4348} ≈ 3.6e5 ✓); line ~425 "von Mises~65.0 MPa" (√(75²−75·37.5+37.5²)=64.95 ✓); line ~432 H_min/H_c split; line ~430 6310 generic-bearing caveat present. | **PASS** |
| open_problems | RESOLVED markers for B166–B190 items | All carried-flag entries now carry "[RESOLVED … via B166–B190/ERRATA-02]" or scoped-resolution markers; genuinely open items (notation reconciliation, Level-C modeling questions, TOC staleness) correctly remain open. Final entry records this re-audit's resolution chain. | **PASS** |
| errata_count | 21 | `audit.errata_count` = 21 = ERR-01..ERR-15 + ERR-16..ERR-21. Consistent. | **PASS** |

## Residual found and fixed during this pass

- **R1 (MINOR, fixed):** the 1979 Sarpkaya paper's official title is *"Vortex-Induced **Oscillations**: A Selective Review"* (ASME/Crossref record), not "…Vibrations…" as written in ERRATA-02 §ERR-19 and originally propagated to `plan/BIBLIOGRAPHY.md` B180 and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`. Fixed in both living documents (BIBLIOGRAPHY.md line 231, GAPS_RESOLVED.md line 121) with an annotation that B180 is authoritative. ERRATA-02's dated text retains the loose wording per the S4 no-retro-edit convention; harmless since DOI/venue/pages are exact.

## Readiness assessment

Per `standards/AUDIT_PROMPT.md`: status may be promoted to `complete_audited` when CRITICAL and MAJOR issues are resolved or waived — audit tallies are critical=0, major=0, moderate=6 (all dispositioned), minor=7 (all dispositioned or waived). All ERR-16..ERR-21 corrections verified independently; bibliography integrity restored. **Promote `00_metadata.json` status to `complete_audited`.**
